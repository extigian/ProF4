# ProF4
Fase 4-componente practico-practicas simuladas

Programación — Código 213023A_2204
UNAD
Duitama 2026
Walter Oswaldo Galvis Castellanos

Descripción del Proyecto
Este trabajo consiste en el desarrollo de un sistema integral orientado a objetos para la empresa **Software FJ**. por medio de la aplicación se busca gestionar el registro de clientes, la administración de servicios y la creación y control de reservas, todo en lenguaje Python.

la idea es no utiliza motores de bases de datos, Toda la gestión de la información se va a hacer mediante objetos y listas en memoria. Para el registro de eventos y errores del sistema, se emplea un archivo de texto plano que almacena un historial con fecha y hora de cada suceso.

Objetivos
- Aplicar los principios de la programación orientada a objetos: la abstracción, herencia, encapsulación y polimorfismo.
- Implementar manejo avanzado de excepciones para garantizar la estabilidad y robustez de la aplicación.
- Desarrollar trabajo en grupo de acuerdo al uso de repositorios en GitHub.

Funcionalidades Principales

Gestión de Clientes
- Registro de clientes por nombre, correo y teléfono.
- Protección de los datos encapsulandolos.

Gestión de Servicios
El sistema ofrece tres servicios, cada uno con su lógica de cálculo de costos:

| Tipo de Servicio | Descripción | Fórmula de Costo |
| --- | --- | --- |
| **Reserva de Sala** | Espacios físicos para reuniones y eventos | Precio base × horas — descuento opcional |
| **Alquiler de Equipo** | Proyectores, portátiles y dispositivos | Precio base × horas × 1.10 (recargo 10%) |
| **Asesoría Especializada** | Consultoría profesional con especialistas | Precio base × horas × 1.19 (IVA 19%) |

Gestión de Reservas
- Creación de reservas enlazando un cliente ya registrado con un servicio.
- Confirmación de reservas con cálculo automático del costo final.
- Cancelación de reservas con validación de estado.
- Control de estados: Pendiente → Confirmado → Cancelado.

Manejo de Errores y Eventos
- Excepciones personalizadas para identificar claramente cada tipo de error.
- Bloques `try/except`, `try/except/else` y `try/except/finally` para el control de flujo ante fallos.
- Encadenamiento de excepciones para conservar el origen de los errores.
- Registro automático de todos los eventos y errores en el archivo `registro_eventos.txt`.

  Walter 3 — Custom Exceptions and Event Logging
  Branch: `walter-3`

Contributions:
Created the base exception class `SystemError` inherited by all custom errors
- Implemented `InvalidDataError` — raised when input validation fails
- Implemented `InvalidReservationError` — raised when reservation operations fail
- Implemented `ServiceNotAvailableError` — raised when a service is unavailable
- Developed the `register_log()` function — writes timestamped events to `registro_eventos.txt`
- Implemented `try/except` blocks in client and service registration methods
- Used `try/except/else` — executes only when no exceptions occur
- Used `try/except/finally` — always executes regardless of errors
- Applied exception chaining using `raise ... from` to preserve original error context

Key concepts applied: Custom Exceptions, Error Handling, Exception Chaining, File I/O

**Commit message:**
Contribution Walter 3 — Exceptions and logging system

Walter 4 — Reservations, Integration and Test Operations
Branch: `walter-4`

Contributions:
- Developed the `Reservation` class with attributes for client, service, duration, and status
- Implemented the `confirm()` method — validates availability, calculates final cost, and handles all error scenarios
- Implemented the `cancel()` method — validates that only confirmed reservations can be cancelled
- Created status constants: Pending → Confirmed → Cancelled
- Developed the `ManagementSystem` class — main controller with in-memory lists for data storage
- Implemented methods: `register_client()`, `register_service()`, `create_reservation()`
- Designed and executed **10 test operations** covering both success and error scenarios:
  - Op 1: Register valid client
  - Op 2: Register client with invalid email
  - Op 3: Register second valid client
  - Op 4: Create Room service
  - Op 5: Create Equipment service
  - Op 6: Create Consulting service
  - Op 7: Create and confirm successful reservation
  - Op 8: Attempt reservation with invalid duration
  - Op 9: Cancel a confirmed reservation
  - Op 10: Attempt to cancel a pending reservation
- Verified system stability — application continues running after every error
- Final verification of all modules working together

Key concepts applied: Class Integration, State Control, Validation, Unit Testing, System Robustness

Commit message:
Contribution Walter 4 — Reservations, tests and final integration
