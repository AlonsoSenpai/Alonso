"""Genera el informe HTML."""
import html


def f(x, d=1, suf=""):
    return "–" if x is None else f"{x:.{d}f}{suf}"


def generar(fecha, moneda, caja, valor, divs, recs, macro, errores):
    col = {"COMPRAR": "#1a7f37", "MANTENER": "#555", "ESPERAR": "#9a6700",
           "REDUCIR/VENDER": "#cf222e"}
    filas = ""
    for r in recs:
        c = col.get(r["accion"], "#cf222e")
        i = r["ind"]
        filas += (
            f"<tr><td><b>{r['ticker']}</b></td>"
            f"<td style='color:{c};font-weight:600'>{html.escape(r['accion'])}</td>"
            f"<td>{moneda} {r['monto']:,.2f}</td><td>{r['puntaje']:+d}</td>"
            f"<td>{f(i['precio'],2)}</td><td>{f(i['rsi'],0)}</td>"
            f"<td>{f(i['yield_pct'],1,'%')}</td><td>{f(r['peso_pct'],1,'%')}</td>"
            f"<td>{f(r['pnl_pct'],1,'%')}</td>"
            f"<td>{html.escape('; '.join(r['razones']) or 'sin señales claras')}"
            + "".join(f"<br><small>• {html.escape(t)}</small>" for t in r["titulares"])
            + "</td></tr>")
    macro_h = "".join(f"<li>{html.escape(t)}</li>" for t in macro["titulares"])
    err = "".join(f"<li>{html.escape(e)}</li>" for e in errores)
    return f"""<!doctype html><html lang="es"><meta charset="utf-8">
<title>Informe de inversión {fecha}</title>
<style>body{{font:15px system-ui;margin:24px;max-width:1200px}}table{{border-collapse:collapse;width:100%}}
td,th{{border-bottom:1px solid #ddd;padding:6px 8px;text-align:left;vertical-align:top}}th{{background:#f6f8fa}}</style>
<h1>Informe de inversión — {fecha}</h1>
<p>Valor cartera: <b>{moneda} {valor:,.2f}</b> · Caja: <b>{moneda} {caja:,.2f}</b> ·
Dividendos YTD: <b>{moneda} {divs:,.2f}</b> (reinvertir vía las compras sugeridas)</p>
<table><tr><th>Ticker</th><th>Acción</th><th>Monto</th><th>Score</th><th>Precio</th><th>RSI</th>
<th>Div.</th><th>Peso</th><th>P&amp;L</th><th>Motivos / noticias</th></tr>{filas}</table>
<h2>Contexto macro (sentimiento {macro['sentimiento']:+d})</h2><ul>{macro_h}</ul>
{'<h2>Avisos</h2><ul>'+err+'</ul>' if err else ''}
<p><small>Análisis automatizado con reglas simples, solo informativo. No es asesoría financiera;
decide y ejecuta tú las operaciones en Racional.</small></p></html>"""
