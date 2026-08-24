"""
==============================================================================
Snippet 5 — DIP (Dependency Inversion) violado a propósito
==============================================================================

NO leas más allá de este docstring hasta que hayas intentado explicar
qué tiene mal. Saltá a "CÓDIGO" abajo solo cuando ya tengas tu respuesta.

------------------------------------------------------------------------------
ANÁLISIS (primera ronda)
------------------------------------------------------------------------------

Principio: D — Dependency Inversion
Tu respuesta: D — CORRECTO
Veredicto: NAIL — 0 descuento
Puntaje después: 70

Tu respuesta (textual):
> Esta es ahora si D, las dependencias deben ir orientadas a
> abstraciones específicas, ya que aqui la implementacion es concreta,
> haciendo que ahora Notificacion Service, dependa ahora si de MySQL,
> cambiar esto a postgresql, te obliga a cambiar el constructor de
> NotificacionService

Por qué está bien:
Letra y concepto correctos. DIP dice exactamente esto: el módulo de
alto nivel (NotificationService) no debe depender de la concreción
(MySQLDatabase), sino de una abstracción. La consecuencia práctica
la clavas bien — cambiar a Postgres te obliga a tocar el constructor
de NotificationService, lo que rompe el "cerrado para modificación" y
acopla innecesariamente.

Tu propuesta de fix (en chat): estructuralmente correcta. Pequeños
issues de sintaxis (no afectan el principio):
- @abstractionmetho → @abstractmethod
- Falta from abc import ABC, abstractmethod
- El type hint db: Repository está OK

==============================================================================
SEGUNDA RONDA — versión más difícil
==============================================================================

La versión original era el DIP clásico: alto nivel → concreción.
Esta versión cambia los nombres (OrderService/EmailClient en vez de
NotificationService/MySQLDatabase) pero el patrón es el mismo:
OrderService CREA su propia instancia de EmailClient en __init__.
Visualmente están separados, pero el alto nivel sigue dependiendo
de la concreción. La trampa es creer que "como están en clases
distintas, ya está".

Tu turno: refactoreá para que OrderService dependa de una abstracción
(NotifyClient o algo similar) y EmailClient sea una implementación
inyectable. Escribí tu código abajo con "# === MI REFACTOR ===".

==============================================================================
CÓDIGO — RONDA 1 (original, sirve de guía)
==============================================================================
"""


class MySQLDatabase:
    def save(self, data):
        print(f"Guardando {data} en MySQL")


class NotificationService:
    def __init__(self):
        self.db = MySQLDatabase()  # Acoplado a MySQL

    def notify(self, user, message):
        # ...lógica de notificación...
        self.db.save(f"Notificación a {user}: {message}")


# =============================================================================
# CÓDIGO — RONDA 2 (más difícil, tu turno)
# =============================================================================
#
# Trampa: "están en clases separadas, ¿qué más querés?". El problema
# NO es que estén separadas — es que OrderService CREA EmailClient
# internamente. La abstracción no aparece por ningún lado.


class EmailClient:
    def send(self, to, subject, body):
        print(f"Enviando email a {to}: {subject}")


class OrderService:
    def __init__(self):
        self.email = EmailClient()  # Sigue acoplado a EmailClient

    def place_order(self, order):
        # ...lógica de orden...
        self.email.send(
            order.customer,
            "Confirmación de orden",
            f"Tu orden #{order.id} fue procesada",
        )


# === MI REFACTOR ===
# (Escribí tu solución acá abajo)
