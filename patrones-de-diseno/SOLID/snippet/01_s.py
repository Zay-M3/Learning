"""
==============================================================================
Snippet 1 — SRP (Single Responsibility) violado a propósito
==============================================================================

NO leas más allá de este docstring hasta que hayas intentado explicar
qué tiene mal. Saltá a "CÓDIGO" abajo solo cuando ya tengas tu respuesta.

------------------------------------------------------------------------------
ANÁLISIS (primera ronda)
------------------------------------------------------------------------------

Principio: S — Single Responsibility
Tu respuesta: S — CORRECTO
Veredicto: NAIL — 0 descuento
Puntaje después: 100

Tu respuesta (textual):
> Viola el principio de S, principio de responsabilidad única, porque
> la clase User, que responde al actor usuario, tiene lógica de envío
> de correos, lo cual para su actor no corresponde como una acción,
> donde esta clase depende de dos actores, el usuario, y el que envía
> emails.

Por qué está bien:
Usaste correctamente el concepto de "actor" que discutimos antes. La
User mezcla alta del usuario (actor: negocio/RRHH) con mail de bienvenida
(actor: comunicaciones/marketing). Dos voces, mismo archivo → SRP violado.

==============================================================================
SEGUNDA RONDA — versión más difícil
==============================================================================

El snippet original era fácil: User con save() y send_email(), dos
cosas que no se mezclan. Esta versión es tramposa: a primera vista
todo parece coherente porque TODO es "sobre facturas". La trampa es
creer que "mismo dominio = misma responsabilidad". NO es así — el
test sigue siendo "razón de cambio / actor", no "dominio".

Identificá los dos (o más) actores metidos adentro y separá lo que
no debería vivir junto.

Tu turno: refactoreá este snippet para que cumpla SRP. Escribí tu
código debajo del código de Ronda 2, con un comentario claro tipo
"# === MI REFACTOR ===" para que pueda distinguirlo.

==============================================================================
CÓDIGO — RONDA 1 (original, sirve de guía)
==============================================================================
"""


class User:
    def __init__(self, name, email):
        self.name = name
        self.email = email

    def save(self):
        # Conectar a la BD y guardar
        print(f"Guardando {self.name} en la BD")

    def send_welcome_email(self):
        # Conectar al SMTP y mandar mail
        print(f"Enviando bienvenida a {self.email}")


# =============================================================================
# CÓDIGO — RONDA 2 (más difícil, tu turno)
# =============================================================================
#
# Trampa: a primera vista todo es "sobre facturas". NO caigas.
# Pregunta clave: ¿quién pide cada cambio? Si hay dos voces, hay
# dos responsabilidades, estén o no en el "mismo dominio".


class Invoice:
    def __init__(self, customer, items):
        self.customer = customer
        self.items = items

    def calculate_total(self):
        return sum(item.price for item in self.items)

    def apply_discount(self, discount_code):
        # Lógica de reglas comerciales (marketing/commerce)
        if discount_code == "PROMO10":
            return self.calculate_total() * 0.9
        if discount_code == "VIP20":
            return self.calculate_total() * 0.8
        return self.calculate_total()

    def send_to_finance(self):
        # Lógica de integración con el sistema de finanzas
        print(f"Enviando factura de {self.customer} a finanzas")


# === MI REFACTOR ===
# (Escribí tu solución acá abajo)

class Invoice: 
    def __init__(self, items, discount):
        self.items = items
        self.discount = discount 
        
    def calculate_total(self):
        return sum(item.price for item in self.items)
    
    def apply_discount(self):
        return self.calculate_total() * self.discount
    
    
    
class Marketing:

    def get_discount(self, discount_code) -> float:
        if discount_code == "PROMO10":
            return 0.9
        if discount_code == "VIP20":
            return 0.8
        else:
            pass
        
class Finance:
    def __init__(self, customer):
        self.customer = customer
    
    def send_to_finance(self):
            print(f"Enviando factura de {self.customer} a finanzas")