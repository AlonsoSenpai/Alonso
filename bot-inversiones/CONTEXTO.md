# Contexto: bot de inversión (Racional / XTB)

## Objetivo del usuario
Bot que revise su cuenta de **Racional** (XTB queda para después, solo cuando el usuario lo indique) y haga:
- Revisión de gráficos y patrones técnicos.
- Recopilación de noticias y contexto mundial que afecte el valor de las acciones.
- Conclusiones y recomendaciones: dónde invertir, cuánto, esperar, comprar, vender.
- Meta: generar ganancias y reinvertirlas, tanto en alzas de precio como en dividendos.

Se usaría **Claude in Chrome** para leer la cuenta de Racional.

## Decisiones tomadas
- Acceso a Racional: **Claude in Chrome en sesión local** (el usuario inicia sesión él mismo; Claude solo lee).
- Formato: **Python + informe HTML**.
- Perfil de riesgo: **moderado** (máx. 10% por posición, caja mínima 5%, máx. 33% de la caja por operación, revisar posiciones con pérdida ≤ -15%).
- XTB: desactivado (`xtb_enabled: false` en `config.json`).

## Estado actual
Código ya subido a la rama `ccr-2e55e07d-hef2xs` del repo `alonsosenpai/alonso`, carpeta `bot-inversiones/`:
- `config.json`: perfil, límites, watchlist (AAPL, MSFT, KO, JNJ, O, VYM, SCHD, VOO; ejemplo, a cambiar) y fuentes RSS.
- `portfolio.example.json`: formato de la cartera (`caja`, `dividendos_recibidos_ytd`, `posiciones[{ticker, acciones, costo_promedio}]`).
- `mercado.py`: histórico y dividendos desde Yahoo Finance, SMA50/200, RSI, momentum 3m, noticias RSS con sentimiento por palabras clave.
- `asesor.py`: puntaje y decisión (COMPRAR / MANTENER / ESPERAR / REDUCIR-VENDER / REVISAR) con monto sugerido.
- `informe.py` y `main.py`: generan `informes/informe-FECHA.html`. Se ejecuta con `python main.py`.
- `CHROME.md`: reglas para leer Racional en modo solo lectura y escribir `portfolio.json`.
- `README.md`.

## Limitaciones encontradas
- La sesión en la nube **bloquea Yahoo Finance** (403 del proxy), así que no se probó con datos reales; la lógica sí se probó con datos sintéticos.
- La sesión en la nube **no tiene acceso a Chrome** del usuario, aunque lo tenga abierto. Claude in Chrome requiere una sesión local en su PC (`claude --chrome` con la extensión instalada).
- El análisis es informativo, no asesoría financiera. Las operaciones las ejecuta el usuario a mano en Racional.

## Próximos pasos
1. En el PC del usuario: clonar el repo, `git checkout ccr-2e55e07d-hef2xs`, entrar a `bot-inversiones/`.
2. Con Racional abierto y la sesión iniciada, pedir a Claude in Chrome que lea la cartera (solo lectura) y escriba `portfolio.json`, siguiendo `CHROME.md`.
3. Ejecutar `python main.py` y revisar el informe.
4. Claude suma el análisis de noticias del mundo y entrega recomendaciones finales.
5. Ajustar la watchlist a los activos reales que se pueden comprar en Racional.
6. Más adelante, cuando el usuario lo diga, activar XTB.

Alternativa sin Chrome: el usuario pasa la cartera (pantallazo, CSV o números) y Claude arma `portfolio.json` y hace el análisis.

## Para pegar en el chat nuevo
> Continúo el proyecto del bot de inversión para Racional. Lee `bot-inversiones/CONTEXTO.md` en la rama `ccr-2e55e07d-hef2xs` y sigue desde "Próximos pasos". Estoy en mi PC con Claude in Chrome y Racional abierto.
