# Regla 1 — Cómo se reconoce un ingreso y un gasto en la sábana de movimientos

## Qué es la sábana
La sábana de movimientos es el listado plano de todos los asientos de un período: una fila por
línea de asiento, con su cuenta contable y su importe. Es el insumo crudo del Estado de Resultados.

## La columna que se suma
La columna `Importe ($)` ya viene con signo: positivo cuando el movimiento es al debe y negativo
cuando es al haber. Se suma esa columna. No se suman `Importe debe ($)` e `Importe haber ($)` por
separado, porque eso obliga a reconstruir el signo a mano y ahí se cuelan los errores.

## Naturaleza de las cuentas
Las cuentas de resultado se leen por su naturaleza, no por el nombre que les puso el ERP:

- Cuentas de ingreso: su naturaleza es acreedora. El saldo de la sábana viene negativo, así que
  el ingreso es el saldo con el signo invertido.
- Cuentas de gasto: su naturaleza es deudora. El saldo de la sábana viene positivo y se usa tal cual.

## Cuadre mínimo antes de calcular
La suma de todos los movimientos al debe debe ser igual a la suma de todos los movimientos al
haber. Si no cuadra, no se calcula nada: primero se corrige la digitación.
