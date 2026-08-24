"""
==============================================================================
Snippet 4 — ISP (Interface Segregation) violado a propósito
==============================================================================

NO leas más allá de este docstring hasta que hayas intentado explicar
qué tiene mal. Saltá a "CÓDIGO" abajo solo cuando ya tengas tu respuesta.

------------------------------------------------------------------------------
ANÁLISIS (primera ronda)
------------------------------------------------------------------------------

Principio: I — Interface Segregation
Tu respuesta: L — INCORRECTA
Veredicto: -15
Puntaje después: 70

Tu respuesta (textual):
> Esta si es L, que las abstracciones sean concretas y no generales,
> la abstraccion worker es para un trabajador, pero el metodo abstracto
> eat, no va al caso, eso podria ser mas bien para un indivuo, animal
> humano, el trabajo lo pueden hacer maquinas y no comen, tiene que
> implementar un metodo que no usan, no deben ser generales por eso,
> deben ser concretas a un proposito

Por qué está mal (y la lección):

La respuesta correcta era I (Interface Segregation Principle).

Lo que pasó: otra vez, el concepto lo clavaste, la letra la erraste.

Tu razonamiento textual — "las abstracciones deben ser concretas, no
generales... no deben implementar métodos que no usan" — es literal
la definición de ISP. Leelo otra vez: dice exactamente eso.

Pero pusiste L en la etiqueta. L no dice eso. L dice que los hijos
deben poder sustituir a los padres sin romper invariantes (lo del
snippet 3 con Square/Rectangle). Acá no hay sustitución rota — hay
una interfaz gorda que obliga a Robot a implementar eat() que no le
sirve.

La diferencia:
- L (Liskov): la pregunta es "¿el hijo puede reemplazar al padre sin
  romper nada?". Foco en la herencia.
- I (Interface Segregation): la pregunta es "¿la interfaz obliga a
  alguien a hacer algo que no necesita?". Foco en interfaces gordas.

Acá Robot no puede dejar de implementar eat() porque la interfaz
Worker lo exige → ISP violado. No hay sustitución rota → no es L.

PATRÓN que se vio en el juego: en L e I, el concepto lo clavaste pero
la letra la erraste. Buena noticia disfrazada — tenés el ojo clínico,
te falta mapearlo a la letra exacta.

==============================================================================
SEGUNDA RONDA — versión más difícil
==============================================================================

La versión original era Worker con work() y eat() — Robot obligado a
implementar eat() que no usa. Esta versión es más tramposa: la interfaz
Vehicle "suena razonable" porque todos los vehículos tienen esos
métodos. La trampa es Bicycle: NO tiene motor, y aún así está obligada
a implementar start_engine() y stop_engine(). La interfaz es demasiado
gorda para el dominio.

Tu turno: dividí Vehicle en interfaces más específicas (EngineVehicle,
WheeledVehicle, etc.) para que Bicycle no tenga que fingir tener motor.
Escribí tu código abajo con "# === MI REFACTOR ===".

==============================================================================
CÓDIGO — RONDA 1 (original, sirve de guía)
==============================================================================
"""

from abc import ABC, abstractmethod


class Worker(ABC):
    @abstractmethod
    def work(self):
        pass

    @abstractmethod
    def eat(self):
        pass


class Human(Worker):
    def work(self):
        print("Humano trabajando")

    def eat(self):
        print("Humano comiendo")


class Robot(Worker):
    def work(self):
        print("Robot produciendo")

    def eat(self):
        # Los robots no comen, pero estoy obligado a implementar esto
        raise NotImplementedError("Los robots no comen")


# =============================================================================
# CÓDIGO — RONDA 2 (más difícil, tu turno)
# =============================================================================
#
# Trampa: "Vehicle suena razonable, todos los vehículos tienen eso".
# NO todos. Bicycle NO tiene motor. La interfaz es demasiado gorda.


from abc import ABC, abstractmethod


class Vehicle(ABC):
    @abstractmethod
    def start_engine(self):
        pass

    @abstractmethod
    def stop_engine(self):
        pass

    @abstractmethod
    def accelerate(self):
        pass

    @abstractmethod
    def brake(self):
        pass

    @abstractmethod
    def honk(self):
        pass


class Bicycle(Vehicle):
    def start_engine(self):
        raise NotImplementedError("Las bicis no tienen motor")

    def stop_engine(self):
        raise NotImplementedError("Las bicis no tienen motor")

    def accelerate(self):
        print("Pedaleando más rápido")

    def brake(self):
        print("Frenando")

    def honk(self):
        print("Riiing!")


# === MI REFACTOR ===
# (Escribí tu solución acá abajo)
