"""Uso: python main.py [portfolio.json]  -> informes/informe-AAAA-MM-DD.html"""
import json
import os
import sys
from datetime import date

import asesor
import informe
import mercado

AQUI = os.path.dirname(os.path.abspath(__file__))


def cargar(nombre):
    with open(os.path.join(AQUI, nombre) if not os.path.isabs(nombre) else nombre) as fh:
        return json.load(fh)


def main():
    cfg = cargar("config.json")
    if cfg.get("broker") != "racional" and not cfg.get("xtb_enabled"):
        sys.exit("XTB está desactivado; solo Racional por ahora.")
    ruta = sys.argv[1] if len(sys.argv) > 1 else "portfolio.json"
    if not os.path.exists(os.path.join(AQUI, ruta)) and not os.path.isabs(ruta):
        ruta = "portfolio.example.json"
        print("portfolio.json no existe; usando portfolio.example.json")
    pf = cargar(ruta)
    mis = {p["ticker"]: p for p in pf["posiciones"]}
    tickers = list(dict.fromkeys(list(mis) + cfg["watchlist"]))

    datos, errores = {}, []
    for t in tickers:
        try:
            datos[t] = (mercado.indicadores(mercado.historico(t)),
                        mercado.noticias(cfg["noticias_rss"], t))
        except Exception as e:
            errores.append(f"{t}: sin datos ({e})")

    valor_pos = sum(mis[t]["acciones"] * datos[t][0]["precio"] for t in mis if t in datos)
    valor = valor_pos + pf["caja"]
    recs = [asesor.decidir(t, ind, noti, mis.get(t), pf["caja"], valor, cfg)
            for t, (ind, noti) in datos.items()]
    orden = {"COMPRAR": 0, "REDUCIR/VENDER": 1}
    recs.sort(key=lambda r: (orden.get(r["accion"], 2), -r["puntaje"]))
    macro = mercado.noticias(cfg["noticias_macro_rss"], max_n=6)

    html_out = informe.generar(date.today().isoformat(), pf["moneda"], pf["caja"], valor,
                               pf.get("dividendos_recibidos_ytd", 0), recs, macro, errores)
    os.makedirs(os.path.join(AQUI, "informes"), exist_ok=True)
    destino = os.path.join(AQUI, "informes", f"informe-{date.today().isoformat()}.html")
    with open(destino, "w") as fh:
        fh.write(html_out)
    print("Informe:", destino)
    for r in recs:
        print(f"{r['ticker']:6} {r['accion']:22} {r['monto']:>10,.2f}  score {r['puntaje']:+d}")


if __name__ == "__main__":
    main()
