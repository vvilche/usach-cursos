# Regla 3 — Todo total se calcula por dos caminos

## Qué es el control de dos caminos
Un total nunca se da por bueno porque salió. Se calcula por dos métodos independientes y se
verifican entre sí. Dos métodos que deben coincidir convierten un error silencioso en un error visible.

## Cómo se aplica al total de gastos
Camino A: sumar los movimientos de todas las cuentas de gasto (clases 4, 5, 6, 7, 8 y 9).
Camino B: tomar los movimientos de las cuentas de ingreso y resultado, y controlar que el total
de resultado coincida con la diferencia entre ambos caminos.

Si el resultado obtenido por un camino no coincide con el otro, hay un error de clasificación y
no se publica el número. Se informa el descuadre y se revisa la clasificación de las cuentas.

## Qué se reporta
Cuando los dos caminos coinciden, se reporta un resultado único. Cuando no coinciden, se reporta
el descuadre como hallazgo, con su monto y la causa probable. Nunca se elige el número que se ve
más razonable.
