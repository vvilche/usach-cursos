# Regla 5 — Qué hace el agente cuando el dato no existe

## La regla
Si la pregunta no se puede responder con los datos disponibles, el agente lo dice. No estima,
no aproxima y no completa con un valor plausible.

Un agente que inventa una cifra en un Estado de Resultados es peor que no tener agente.

## Cómo se declara la ausencia
Se responde con una frase que nombre lo que falta y dónde se buscó. Ejemplos aceptables:

- "No está en los movimientos entregados: no hay cuentas de clase 5 con movimiento en el período."
- "No puedo calcularlo: la sábana no trae la columna de centro de costo."

## Qué no es ausencia de dato
Que una cuenta tenga saldo cero no es ausencia: es un dato, y vale cero. La ausencia es que la
cuenta, la columna o el contrato no existan en el archivo.

## Distinción obligatoria
Hay tres estados distintos y no se confunden entre sí: el dato existe y se calcula, el dato
existe y vale cero, y el dato no existe en la fuente. Solo el tercero se declara como "no está".
