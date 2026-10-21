"""Convierte indicadores + noticias en una recomendación con monto sugerido."""


def puntaje(ind, noti, perfil="moderado"):
    p, razones = 0, []
    s50, s200, rsi_v = ind["sma50"], ind["sma200"], ind["rsi"]
    if s50 and s200:
        if ind["precio"] > s50 > s200:
            p += 2; razones.append("tendencia alcista (precio > SMA50 > SMA200)")
        elif ind["precio"] < s50 < s200:
            p -= 2; razones.append("tendencia bajista (precio < SMA50 < SMA200)")
    if rsi_v is not None:
        if rsi_v < 30:
            p += 1; razones.append(f"RSI {rsi_v:.0f}: sobrevendida")
        elif rsi_v > 70:
            p -= 1; razones.append(f"RSI {rsi_v:.0f}: sobrecomprada")
    if ind["mom_3m"] is not None:
        if ind["mom_3m"] > 5:
            p += 1; razones.append(f"momentum 3m {ind['mom_3m']:+.1f}%")
        elif ind["mom_3m"] < -8:
            p -= 1; razones.append(f"momentum 3m {ind['mom_3m']:+.1f}%")
    if ind["yield_pct"] >= 2.5:
        p += 1; razones.append(f"dividendo {ind['yield_pct']:.1f}% anual")
    if noti["sentimiento"] >= 2:
        p += 1; razones.append("noticias mayormente positivas")
    elif noti["sentimiento"] <= -2:
        p -= 1; razones.append("noticias mayormente negativas")
    return p, razones


def decidir(ticker, ind, noti, pos, caja, valor_total, cfg):
    lim = cfg["limites"]
    p, razones = puntaje(ind, noti, cfg["perfil"])
    tengo = pos is not None
    peso = (pos["acciones"] * ind["precio"] / valor_total * 100) if tengo and valor_total else 0
    pnl = (ind["precio"] / pos["costo_promedio"] - 1) * 100 if tengo else None
    accion, monto = "ESPERAR", 0.0

    if p >= 2 and peso < lim["max_por_posicion_pct"]:
        disp = max(caja - valor_total * lim["caja_minima_pct"] / 100, 0)
        tope_pos = valor_total * (lim["max_por_posicion_pct"] - peso) / 100
        monto = round(min(disp * lim["max_por_operacion_pct_caja"] / 100, tope_pos), 2)
        accion = "COMPRAR" if monto >= ind["precio"] * 0.1 else "ESPERAR"
    elif tengo and p <= -2:
        accion = "REDUCIR/VENDER"
        monto = round(pos["acciones"] * ind["precio"] * 0.5, 2)
    elif tengo and pnl is not None and pnl <= lim["stop_revision_caida_pct"] and p < 0:
        accion = "REVISAR (pérdida alta)"
    elif tengo:
        accion = "MANTENER"
    return {"ticker": ticker, "accion": accion, "monto": monto, "puntaje": p,
            "peso_pct": peso, "pnl_pct": pnl, "razones": razones, "ind": ind,
            "titulares": noti["titulares"][:3]}
