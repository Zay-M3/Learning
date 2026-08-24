# SOLID — Práctica con snippets rotos

Cada archivo `0X_principio.py` tiene **dos rondas**:

| Sección | Qué hay |
|---|---|
| Docstring arriba | Análisis de la primera ronda: tu respuesta, mi veredicto, deducción, puntaje y razón |
| `CÓDIGO — RONDA 1` | El snippet original roto (te sirve de guía para refactorizar) |
| `CÓDIGO — RONDA 2` | Snippet más difícil, diseñado para confundirte. **Acá escribís tu refactor** abajo de `# === MI REFACTOR ===` |

## Archivos

| Archivo | Principio que rompe |
|---|---|
| `01_s.py` | SRP — Single Responsibility |
| `02_o.py` | OCP — Open/Closed |
| `03_l.py` | LSP — Liskov Substitution |
| `04_i.py` | ISP — Interface Segregation |
| `05_d.py` | DIP — Dependency Inversion |

## Trampas de la Ronda 2 (spoiler — leelas solo si querés pista)

- **01_s (Invoice)**: parece coherente porque todo es "sobre facturas". El test sigue siendo **actor / razón de cambio**, no "dominio".
- **02_o (NotificationService)**: parece OCP-friendly porque hay polimorfismo. La trampa es el `if/elif` dentro del `notify` para ELEGIR la estrategia.
- **03_l (LimitedCounter)**: parece "una mejora razonable". La trampa es que el `increment` del hijo PUEDE no incrementar — silenciosamente.
- **04_i (Vehicle/Bicycle)**: "todos los vehículos tienen motor" — NO. Bicycle no. La interfaz es demasiado gorda.
- **05_d (OrderService/EmailClient)**: visualmente están separados, pero `OrderService` CREA `EmailClient` internamente. La abstracción no existe.

## Reglas del juego (recordatorio)

- Arrancás con **100 puntos**.
- Por cada snippet: decime qué principio viola y por qué.
- Yo te juzgo y descuento según la tabla.
- No vale "no sé" sin intentar: decime qué pensás y por qué.

## Tabla de descuentos

| Resultado | Descuento |
|---|---|
| Nail (principio + razón claros) | 0 |
| Principio OK, razón floja o incompleta | -5 |
| Principio OK, razón equivocada | -10 |
| Principio mal, pero con reasoning salvable | -15 |
| Principio mal, sin reasoning | -20 |
| Tiro al aire sin pensar | -25 |

## Siguiente paso

Ronda 2: refactoreá cada `CÓDIGO — RONDA 2` en su archivo. Cuando termines uno, avisame y te lo reviso con bisturí.

## Resumen de la Ronda 1 (70 / 100)

| Snippet | Letra | Veredicto |
|---|---|---|
| 01_s | S | NAIL |
| 02_o | O | NAIL |
| 03_l | L | -15 (diste D) |
| 04_i | I | -15 (diste L) |
| 05_d | D | NAIL |
