Phase 4 — Practical Component — Simulated Practice Exercises

Programming — Code 213023A_2204 | UNAD Duitama — 2026

 Walter Oswaldo Galvis Castellanos

---

Project Description

This project consists of the development of a comprehensive object-oriented system for the company Software FJ. Through this application, the goal is to manage client registration, service administration, and the creation and control of reservations — all built using the Python programming language.

The system does **not** use database engines. All information management is carried out entirely using objects and in-memory lists. For logging system events and errors, a plain text file is used to store a history including the date and time of each occurrence.

---

Objectives

- Apply the principles of Object-Oriented Programming: **abstraction, inheritance, encapsulation, and polymorphism**.
- Implement advanced exception handling to ensure application stability and robustness.
- Develop group work practices through the use of GitHub repositories.

---

## Main Features

Client Management

- Register clients by name, email, and phone number.
- Protect client data through **encapsulation**.

Service Management

The system offers three types of services, each with its own cost calculation logic:

Table

| Service Type | Description | Cost Formula |
| --- | --- | --- |
| **Room Reservation** | Physical spaces for meetings and events | Base price × hours − optional discount |
| **Equipment Rental** | Projectors, laptops, and devices | Base price × hours × 1.10 (10% surcharge) |
| **Specialized Consulting** | Professional consulting with specialists | Base price × hours × 1.19 (19% tax included) |

### Reservation Management

- Create reservations by linking a registered client with an available service.
- Confirm reservations with automatic final cost calculation.
- Cancel reservations with status validation.
- Status control: **Pending → Confirmed → Cancelled**.

### Error and Event Handling

- **Custom exceptions** to clearly identify each type of error.
- Use of `try/except`, `try/except/else`, and `try/except/finally` blocks for flow control in the event of failures.
- **Exception chaining** to preserve the original cause of errors.
- Automatic logging of all events and errors to the file `registro_eventos.txt`.

  ### Walter 1 — Base Structure and Client Class
- Defined the abstract class Entity as the base for all system elements
- Implemented the Client class with protected attributes
- Added data validation for name, email, and phone
- Used encapsulation with read-only properties
| **Reserva de Sala** | Espacios físicos para reuniones y eventos | Precio base × horas — descuento opcional |
| **Alquiler de Equipo** | Proyectores, portátiles y dispositivos | Precio base × horas × 1.10 (recargo 10%) |
| **Asesoría Especializada** | Consultoría profesional con especialistas | Precio base × horas × 1.19 (IVA 19%) |

Gestión de Reservas
- Creación de reservas enlazando un cliente ya registrado con un servicio.
- Confirmación de reservas con cálculo automático del costo final.
- Cancelación de reservas con validación de estado.
- Control de estados: Pendiente → Confirmado → Cancelado.

- ### Walter 2 — Services and Polymorphism
**Branch:** `walter-2`

**Contributions:**
- Defined the abstract class `Service` with common attributes and methods
- Developed `RoomService` class — calculates cost without surcharges
- Developed `EquipmentService` class — adds 10% surcharge to base cost
- Developed `ConsultingService` class — includes 19% tax in final cost
- Implemented `calculate_cost()` method with optional discount parameter in all three services
- Applied polymorphism — each service implements the same method with its own logic
- Method overloading — using default parameters

**Key concepts applied:** Inheritance, Polymorphism, Method Overloading

**Commit message:**
Contribution Walter 2 — Services and polymorphism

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
