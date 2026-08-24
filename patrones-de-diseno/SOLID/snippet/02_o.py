"""
==============================================================================
Snippet 2 — OCP (Open/Closed) violado a propósito
==============================================================================

NO leas más allá de este docstring hasta que hayas intentado explicar
qué tiene mal. Saltá a "CÓDIGO" abajo solo cuando ya tengas tu respuesta.

------------------------------------------------------------------------------
ANÁLISIS (primera ronda)
------------------------------------------------------------------------------

Principio: O — Open/Closed
Tu respuesta: O — CORRECTO
Veredicto: NAIL — 0 descuento
Puntaje después: 100

Tu respuesta (textual):
> Viola el principio O, abierto a extensión, pero no a modificación, si
> debes modificar un método cada vez que necesitas extenderlo, no es
> óptimo, ya que puedes llegar a tocar lógica de muchas otras cosas
> que no debías.

Por qué está bien:
Capturaste la esencia del OCP. La clase NO está abierta a extensión sin
modificación — cada nuevo tipo de cliente te obliga a tocar calculate,
y en ese touch podés romper las ramas vecinas. La forma sana es delegar
a una jerarquía/estrategia que se enchufa sin tocar lo existente.

==============================================================================
SEGUNDA RONDA — versión más difícil
==============================================================================

La versión original era un if/elif grande — OCP violado "a la vista".
Esta versión es tramposa: usa el patrón Strategy (polimorfismo) y ESO
es open/closed-friendly. PERO el NotificationService sigue teniendo un
if/elif para ELEGIR la estrategia. La trampa es creer que "ya está
bien porque hay polimorfismo".

El test real: ¿agregar un canal nuevo te obliga a tocar el servicio?
Si sí, OCP sigue violado — solo que más sutil.

Tu turno: refactoreá para que agregar un canal nuevo NO toque el
servicio central. Escribí tu código abajo con "# === MI REFACTOR ===".

==============================================================================
CÓDIGO — RONDA 1 (original, sirve de guía)
==============================================================================
"""


class DiscountCalculator:
    def calculate(self, customer_type, amount):
        if customer_type == "regular":
            return amount
        elif customer_type == "premium":
            return amount * 0.9
        elif customer_type == "vip":
            return amount * 0.8
        elif customer_type == "employee":
            return amount * 0.5
        # Cada vez que agregan un tipo nuevo, modifico este método


# =============================================================================
# CÓDIGO — RONDA 2 (más difícil, tu turno)
# =============================================================================
#
# Trampa: "ya hay polimorfismo, ¿qué más querés?". El polimorfismo está
# bien, pero la SELECCIÓN de la estrategia está cerrada en el servicio.
# Eso es lo que tenés que abrir.

from abc import ABC, abstractmethod


class NotificationStrategy(ABC):
    @abstractmethod
    def send(self, message):
        pass


class EmailStrategy(NotificationStrategy):
    def send(self, message):
        print(f"Email: {message}")


class SMSStrategy(NotificationStrategy):
    def send(self, message):
        print(f"SMS: {message}")


class PushStrategy(NotificationStrategy):
    def send(self, message):
        print(f"Push: {message}")


class NotificationService:
    def notify(self, channel, message):
        if channel == "email":
            strategy = EmailStrategy()
        elif channel == "sms":
            strategy = SMSStrategy()
        elif channel == "push":
            strategy = PushStrategy()
        else:
            raise ValueError(f"Unknown channel: {channel}")

        strategy.send(message)


# === MI REFACTOR ===
# (Escribí tu solución acá abajo)
