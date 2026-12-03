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
