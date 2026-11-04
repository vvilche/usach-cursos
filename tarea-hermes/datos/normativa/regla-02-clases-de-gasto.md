# Regla 2 — Las clases de gasto son cinco, no una

## La trampa
En el plan de cuentas chileno los gastos no viven solo en la clase 4. También hay gastos en las
clases 6 y 7, y en algunas empresas hay cuentas de la clase 5 y de las clases 8 y 9.

Si un cálculo suma únicamente las cuentas 4xxx, el resultado queda inflado en el monto exacto de
las clases que omitió. No aparece ningún mensaje de error: el número sale, se ve razonable y está mal.

## La regla
El total de gastos se calcula sumando las cuentas cuya primera cifra esté en 4, 5, 6, 7, 8 o 9.

## La trampa del prefijo en Python
Para filtrar por clase de cuenta no se usa `startswith("4")` sobre cualquier grupo de cuentas:
un prefijo corto puede no matchear lo que se espera y devolver cero en silencio, sin lanzar error.
Se compara sobre la primera cifra del código (`c[0] in "456789"`).

El caso equivalente con patrimonio es conocido: el patrimonio es el subgrupo 230x, y filtrar
con `startswith("23")` no matchea la cuenta 2301001. Hay que comparar `c[:3] == "230"`.

## El caso del impuesto a la renta
La cuenta de impuesto a la renta pertenece a la clase 7. Si el total que se obtiene sumando solo
las cuentas 4xxx no incluye las clases 6 y 7, el resultado del ejercicio queda inflado y la
utilidad que se reporta no es la utilidad contable.
