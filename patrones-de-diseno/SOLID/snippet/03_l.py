"""
==============================================================================
Snippet 3 — LSP (Liskov Substitution) violado a propósito
==============================================================================

NO leas más allá de este docstring hasta que hayas intentado explicar
qué tiene mal. Saltá a "CÓDIGO" abajo solo cuando ya tengas tu respuesta.

------------------------------------------------------------------------------
ANÁLISIS (primera ronda)
------------------------------------------------------------------------------

Principio: L — Liskov Substitution
Tu respuesta: D — INCORRECTA
Veredicto: -15
Puntaje después: 85

Tu respuesta (textual):
> D, que las dependencias estén orientadas a abstracciones no a
> implementaciones concretas, iba a decir que L, que los hijos puedan
> sustituir el comportamiento de sus padres, pero no veo herencia,
> veo una dependencia.

Por qué está mal (y la lección):

Lo que pasó, en orden:
1. Tuviste L correcto en la cabeza — "los hijos puedan sustituir el
   comportamiento de sus padres" es textual el LSP. Bien.
2. Lo descartaste mal — dijiste "no veo herencia, veo una dependencia".
   La herencia está literal en el código: class Square(Rectangle).
   Eso ES herencia de libro.
3. Te fuiste a D, pero D no aplica acá. El DIP trata de que un módulo
   de alto nivel dependa de una abstracción, no de una clase concreta
   (ej. NotificationService → MySQLDatabase directo). En este snippet
   no hay ninguna abstracción de por medio — solo una clase padre y
   una hija que la extiende. No hay "dependencia de implementación
   concreta" que invertir.

La violación de L está en que Square cambia el comportamiento de
set_width y set_height respecto al contrato de Rectangle. Si tenés
una función que recibe un Rectangle y hace:
    r.set_width(5); assert r.height == original
esa función se rompe si le pasás un Square — porque Square.set_width
también cambia height. El hijo no puede sustituir al padre sin romper
invariantes → L violado.

LECCIÓN: cuando tengas dos candidatos en la cabeza, no descartes el
que parece "no encajar" sin chequear. Mirá el código: ¿hay class X(Y)?
Si sí, es herencia, y entra al terreno de L.

ACLARACIÓN sobre la sintaxis Python: los paréntesis en
class Square(Rectangle): son la sintaxis de herencia en Python, no una
llamada a función. Es distinto a:
- class Square(Rectangle):  → herencia (Square ES-UN Rectangle)
- self.db = MySQLDatabase()  → dependencia (la clase USA MySQLDatabase)

==============================================================================
SEGUNDA RONDA — versión más difícil
==============================================================================

La versión original era Square/Rectangle: el hijo cambia estado que
el padre no esperaba. Esta versión es más sutil: LimitedCounter PARECE
una mejora razonable (agrega un máximo). La trampa es que el
increment del hijo PUEDE no incrementar — silenciosamente, sin error.
Si cualquier código asume "increment siempre suma 1" (el contrato del
padre), se rompe con LimitedCounter y NO se entera.

Tu turno: refactoreá para que la jerarquía no rompa el contrato.
Escribí tu código abajo con "# === MI REFACTOR ===".

==============================================================================
CÓDIGO — RONDA 1 (original, sirve de guía)
==============================================================================
"""


class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def set_width(self, w):
        self.width = w

    def set_height(self, h):
        self.height = h

    def area(self):
        return self.width * self.height


class Square(Rectangle):
    def set_width(self, w):
        self.width = w
        self.height = w  # ¡También cambia height!

    def set_height(self, h):
        self.width = h
        self.height = h  # ¡También cambia width!


# =============================================================================
# CÓDIGO — RONDA 2 (más difícil, tu turno)
# =============================================================================
#
# Trampa: parece "una mejora razonable" (agregaste un máximo). PERO el
# contrato del padre es "increment SIEMPRE suma 1". El hijo lo rompe
# silenciosamente. La función externa que hacía assert value == old + 1
# se rompe sin enterarse.


class Counter:
    def __init__(self):
        self.value = 0

    def increment(self):
        self.value += 1

    def decrement(self):
        self.value -= 1

    def get_value(self):
        return self.value


class LimitedCounter(Counter):
    def __init__(self, max_value):
        super().__init__()
        self.max_value = max_value

    def increment(self):
        if self.value >= self.max_value:
            return  # ¡Silenciosamente no hace nada!
        super().increment()


# === MI REFACTOR ===
# (Escribí tu solución acá abajo)
