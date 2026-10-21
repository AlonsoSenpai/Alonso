"""Datos de mercado, indicadores técnicos y noticias (solo stdlib)."""
import json
import re
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

UA = {"User-Agent": "Mozilla/5.0 (bot-inversiones)"}


def _get(url, timeout=15):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


def historico(ticker, rango="1y"):
    """Cierres diarios, dividendos y precio actual desde Yahoo Finance."""
    url = (f"https://query1.finance.yahoo.com/v8/finance/chart/{ticker}"
           f"?range={rango}&interval=1d&events=div")
    data = json.loads(_get(url))["chart"]["result"][0]
    cierres = [c for c in data["indicators"]["quote"][0]["close"] if c is not None]
    divs = data.get("events", {}).get("dividends", {})
    div_12m = sum(d["amount"] for d in divs.values())
    return {"cierres": cierres, "precio": cierres[-1], "div_12m": div_12m}


def sma(xs, n):
    return sum(xs[-n:]) / n if len(xs) >= n else None


def rsi(xs, n=14):
    if len(xs) <= n:
        return None
    gan = per = 0.0
    for a, b in zip(xs[-n - 1:-1], xs[-n:]):
        d = b - a
        gan += max(d, 0)
        per += max(-d, 0)
    if per == 0:
        return 100.0
    return 100 - 100 / (1 + gan / per)


def indicadores(h):
    c = h["cierres"]
    maximo = max(c)
    return {
        "precio": h["precio"],
        "sma50": sma(c, 50),
        "sma200": sma(c, 200),
        "rsi": rsi(c),
        "mom_3m": (c[-1] / c[-63] - 1) * 100 if len(c) > 63 else None,
        "caida_max_pct": (c[-1] / maximo - 1) * 100,
        "yield_pct": h["div_12m"] / c[-1] * 100,
    }


POS = {"beats", "surge", "record", "upgrade", "growth", "raises", "dividend increase", "profit", "rally", "gains"}
NEG = {"miss", "plunge", "downgrade", "lawsuit", "recession", "cuts", "layoffs", "probe", "fraud", "losses", "crash", "inflation"}


def noticias(urls, ticker="", max_n=8):
    """Titulares RSS con un puntaje simple de sentimiento por palabras clave."""
    out = []
    for u in urls:
        try:
            raiz = ET.fromstring(_get(u.format(ticker=urllib.parse.quote(ticker))))
        except Exception:
            continue
        for it in raiz.iter("item"):
            t = (it.findtext("title") or "").strip()
            if t:
                out.append(t)
    vistos, unicos = set(), []
    for t in out:
        if t.lower() not in vistos:
            vistos.add(t.lower())
            unicos.append(t)
    unicos = unicos[:max_n]
    score = 0
    for t in unicos:
        w = set(re.findall(r"[a-z]+", t.lower())) | {t.lower()}
        score += sum(1 for p in POS if p in t.lower()) - sum(1 for n in NEG if n in t.lower())
    return {"titulares": unicos, "sentimiento": score}
