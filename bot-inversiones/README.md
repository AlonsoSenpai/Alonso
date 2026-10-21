# Bot de inversión (Racional; XTB desactivado)

Analiza tu cartera y una watchlist: tendencia (SMA50/200), RSI, momentum, dividendos y
noticias (RSS) y entrega recomendaciones (comprar / mantener / esperar / reducir) con monto
sugerido según perfil **moderado** (máx. 10% por posición, caja mínima 5%).

    cp portfolio.example.json portfolio.json   # editar o dejar que Claude in Chrome lo llene
    python main.py                             # genera informes/informe-FECHA.html

- Solo librería estándar de Python 3.
- `config.json`: perfil, límites, watchlist y fuentes de noticias.
- `xtb_enabled: false` hasta que se active XTB.
- Ver `CHROME.md` para la lectura de Racional. Informativo, no es asesoría financiera.
