# Revisión de Racional con Claude in Chrome (sesión local)

Reglas: **solo lectura**. Nunca comprar, vender, transferir ni cambiar datos de la cuenta.
Nunca pedir ni guardar la contraseña: el usuario inicia sesión él mismo.

1. El usuario abre Racional en Chrome y entra a su cuenta.
2. Claude in Chrome lee: caja disponible, posiciones (ticker, acciones, costo promedio),
   dividendos recibidos, y si es posible el gráfico de cada posición.
3. Con eso escribe `portfolio.json` (formato en `portfolio.example.json`).
4. Corre `python main.py` (en el PC del usuario, que sí tiene acceso a Yahoo/RSS).
5. Claude revisa el informe, suma contexto de noticias del mundo y entrega las
   recomendaciones: dónde invertir, cuánto, esperar, comprar o vender.
6. El usuario ejecuta las operaciones a mano en Racional.
