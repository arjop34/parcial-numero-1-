"""
GRUPO B - Ejercicio 3

Instrucciones:
  a) Identifique el error en la llamada a filter y explique cómo corregirlo.
  b) Indique si el paradigma es Imperativo o Declarativo y justifique su respuesta.
"""

palabras = ["python", "java", "javascript", "kotlin", "ruby", "go"]

resultado = sorted(
    map(str.upper, filter(lambda w: len(w) > 4, palabras))
)

print(resultado)

"El error está en filter(len(w) > 4, palabras) porque filter necesita una función no una expresión, al ejecutarlo así, Python da un NameError. Se corrige usando lambda"
"Es declarativo, porque le dice a la computadora qué quiere lograr filtrar las palabras y ponerlas en mayúsculas y tambien ordenar, sin decirle paso a paso cómo recorrer la lista."