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
