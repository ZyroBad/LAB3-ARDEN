# Laboratorio 3 - Problema 2

## Descripcion

Esta branch contiene la solucion del Problema 2 del Laboratorio 3.

El objetivo es utilizar el Lema de Arden para encontrar la expresion regular equivalente al automata dado en el enunciado, dejando escrito todo el procedimiento.

La solucion completa se encuentra en el documento PDF:

```text
Problema_2_Lema_de_Arden_Sebastian_Lemus.pdf
```

## Tema principal

El Problema 2 trabaja la transformacion de un automata a una expresion regular mediante sistemas de ecuaciones regulares.

Para resolverlo se aplica el Lema de Arden, que permite despejar ecuaciones de la forma:

```text
R = Q + RP
```

Cuando `epsilon` no pertenece a `P`, la solucion puede escribirse como:

```text
R = QP*
```

## Procedimiento general

El desarrollo del PDF sigue esta idea:

1. Identificar los estados del automata.
2. Escribir una ecuacion regular para cada estado.
3. Incluir las transiciones salientes con sus simbolos correspondientes.
4. Agregar `epsilon` en las ecuaciones de los estados finales.
5. Sustituir ecuaciones hasta reducir el sistema.
6. Aplicar el Lema de Arden cuando aparece una ecuacion recursiva.
7. Despejar la expresion regular asociada al estado inicial.

## Archivo incluido

```text
Problema_2_Lema_de_Arden_Sebastian_Lemus.pdf
```

Este archivo contiene el procedimiento manuscrito escaneado, incluyendo ecuaciones, sustituciones y el resultado final.

## Aclaracion sobre branches

Esta branch `problema-2` contiene unicamente la solucion del Problema 2. La informacion general del laboratorio esta en `main` y la solucion del Problema 1 se encuentra en `problema-1`.
