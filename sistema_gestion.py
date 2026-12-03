# ==========================================================
# CLIENT, SERVICE AND RESERVATION MANAGEMENT SYSTEM
# Company: Software FJ
# Phase 4 — Programming 213023A_2204 — UNAD
# Developed by: Walter Oswaldo Galvis Castellanos
# ==========================================================

from abc import ABC, abstractmethod
from datetime import datetime
from math import isfinite
from pathlib import Path


def register_log(message, log_type="INFO"):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_line = f"[{timestamp}] [{log_type}] {message}"
    log_path = Path(__file__).resolve().with_name("event_log.txt")
    with log_path.open("a", encoding="utf-8") as file:
        file.write(log_line + "\n")
    print(log_line)


# --- Custom Exceptions ---
class ManagementSystemError(Exception):
    """Base exception for errors raised by the management system."""


class InvalidDataError(ManagementSystemError):
    """Raised when input data is invalid."""


class InvalidReservationError(ManagementSystemError):
    """Raised when a reservation operation is invalid."""


class ServiceNotAvailableError(ManagementSystemError):
    """Raised when a service is unavailable."""


# --- Base Entity ---
class Entity(ABC):
    _counter = 0

    def __init__(self):
        Entity._counter += 1
        self._id = Entity._counter

    @property
    def id(self):
        return self._id

    @abstractmethod
    def display_information(self):
        """Return a human-readable description of the entity."""


# --- Client Class ---
class Client(Entity):
    def __init__(self, name, email, phone):
        if not all(isinstance(value, str) for value in (name, email, phone)):
            raise InvalidDataError("Client fields must be strings")
        self._name = name.strip()
        self._email = email.strip()
        self._phone = phone.strip()
        self._validate_data()
        super().__init__()

    def _validate_data(self):
        if len(self._name) < 2:
            raise InvalidDataError("Name must have at least 2 characters")
        if (
            self._email.count("@") != 1
            or any(character.isspace() for character in self._email)
        ):
            raise InvalidDataError("Email does not have a valid format")
        local, domain = self._email.rsplit("@", 1)
        domain_labels = domain.split(".")
        if (
            not local
            or not domain
            or len(domain_labels) < 2
            or any(
                not label
                or label.startswith("-")
                or label.endswith("-")
                or not all(character.isalnum() or character == "-" for character in label)
                for label in domain_labels
            )
            or not all(character.isascii() for character in local)
        ):
            raise InvalidDataError("Email does not have a valid format")
        if (
            len(self._phone) < 7
            or not self._phone.isascii()
            or not self._phone.isdigit()
        ):
            raise InvalidDataError("Phone number must contain at least 7 digits")

    @property
    def name(self):
        return self._name

    @property
    def email(self):
        return self._email

    @property
    def phone(self):
        return self._phone

    def display_information(self):
        return (
            f"Client #{self.id}: {self.name} | "
            f"Email: {self.email} | Phone: {self.phone}"
        )


# --- Service Hierarchy ---
class Service(ABC):
    def __init__(self, name, base_price, available=True):
        if not isinstance(name, str):
            raise InvalidDataError("Service name must be a string")
        name = name.strip()
        if not name:
            raise InvalidDataError("Service name cannot be empty")
        if (
            isinstance(base_price, bool)
            or not isinstance(base_price, (int, float))
            or not isfinite(base_price)
            or base_price < 0
        ):
            raise InvalidDataError("Base price must be a non-negative finite number")
        if not isinstance(available, bool):
            raise InvalidDataError("Availability must be a boolean")

        self._name = name
        self._base_price = base_price
        self._available = available

    @property
    def name(self):
        return self._name

    @property
    def base_price(self):
        return self._base_price

    @property
    def available(self):
        return self._available

    @abstractmethod
    def calculate_cost(self, duration=1, discount=0):
        """Calculate the service cost for the requested duration."""

    @abstractmethod
    def description(self):
        """Return a human-readable service description."""

    def set_availability(self, status):
        if not isinstance(status, bool):
            raise InvalidDataError("Availability must be a boolean")
        self._available = status

    @staticmethod
    def _validate_pricing(duration, discount):
        if (
            isinstance(duration, bool)
            or not isinstance(duration, (int, float))
            or not isfinite(duration)
            or duration <= 0
        ):
            raise InvalidDataError("Duration must be a positive finite number of hours")
        if (
            isinstance(discount, bool)
            or not isinstance(discount, (int, float))
            or not isfinite(discount)
            or not 0 <= discount <= 100
        ):
            raise InvalidDataError("Discount must be between 0 and 100 percent")

    @staticmethod
    def _validate_calculated_cost(cost):
        if not isfinite(cost) or cost < 0:
            raise InvalidDataError("Calculated cost must be a finite non-negative number")
        return cost


class RoomService(Service):
    def __init__(self, name, base_price, capacity, available=True):
        super().__init__(name, base_price, available)
        if isinstance(capacity, bool) or not isinstance(capacity, int) or capacity <= 0:
            raise InvalidDataError("Capacity must be a positive integer")
        self._capacity = capacity

    def calculate_cost(self, duration=1, discount=0):
        self._validate_pricing(duration, discount)
        cost = self._base_price * duration * (1 - discount / 100)
        return self._validate_calculated_cost(cost)

    @property
    def capacity(self):
        return self._capacity

    def description(self):
        return (
            f"Room: '{self.name}' — Capacity: {self._capacity} people — "
            f"Base price: ${self.base_price:,.2f}"
        )


class EquipmentService(Service):
    def __init__(self, name, base_price, equipment_type, available=True):
        super().__init__(name, base_price, available)
        if not isinstance(equipment_type, str) or not equipment_type.strip():
            raise InvalidDataError("Equipment type cannot be empty")
        self._equipment_type = equipment_type.strip()

    def calculate_cost(self, duration=1, discount=0):
        self._validate_pricing(duration, discount)
        cost = self._base_price * duration * 1.10 * (1 - discount / 100)
        return self._validate_calculated_cost(cost)

    @property
    def equipment_type(self):
        return self._equipment_type

    def description(self):
        return (
            f"Equipment: '{self.name}' — Type: {self._equipment_type} — "
            f"Base price: ${self.base_price:,.2f}"
        )


class ConsultingService(Service):
    def __init__(self, name, base_price, consultant, available=True):
        super().__init__(name, base_price, available)
        if not isinstance(consultant, str) or not consultant.strip():
            raise InvalidDataError("Consultant name cannot be empty")
        self._consultant = consultant.strip()

    def calculate_cost(self, duration=1, discount=0):
        self._validate_pricing(duration, discount)
        cost = self._base_price * duration * 1.19 * (1 - discount / 100)
        return self._validate_calculated_cost(cost)

    @property
    def consultant(self):
        return self._consultant

    def description(self):
        return (
            f"Consulting: '{self.name}' — Consultant: {self._consultant} — "
            f"Base price: ${self.base_price:,.2f}"
        )


# --- Reservation Class ---
class Reservation(Entity):
    STATUS_PENDING = "Pending"
    STATUS_CONFIRMED = "Confirmed"
    STATUS_CANCELLED = "Cancelled"

    def __init__(self, client, service, duration):
        if not isinstance(client, Client):
            raise InvalidDataError("Reservation requires a valid client")
        if not isinstance(service, Service):
            raise InvalidDataError("Reservation requires a valid service")
        Service._validate_pricing(duration, 0)
        super().__init__()

        self._client = client
        self._service = service
        self._duration = duration
        self._status = self.STATUS_PENDING
        self._final_cost = 0

    def confirm(self, discount=0):
        if self._status != self.STATUS_PENDING:
            raise InvalidReservationError("Only pending reservations can be confirmed")

        try:
            if not self._service.available:
                raise ServiceNotAvailableError(
                    f"The service '{self._service.name}' is not available"
                )
            self._final_cost = self._service.calculate_cost(self._duration, discount)
            self._status = self.STATUS_CONFIRMED
            register_log(
                f"Reservation confirmed — Client: {self._client.name} | "
                f"Service: {self._service.name} | Cost: ${self._final_cost:,.2f}"
            )
            return True
        except ServiceNotAvailableError as error:
            register_log(f"Confirmation failed: {error}", "ERROR")
            raise InvalidReservationError(f"Could not confirm: {error}") from error
        except InvalidDataError as error:
            register_log(f"Confirmation failed: {error}", "ERROR")
            raise
        finally:
            register_log(f"Process finished for Reservation #{self.id}")

    def cancel(self):
        if self._status != self.STATUS_CONFIRMED:
            error = InvalidReservationError("Only confirmed reservations can be cancelled")
            register_log(f"Cancellation failed: {error}", "ERROR")
            raise error

        self._status = self.STATUS_CANCELLED
        register_log(
            f"Reservation cancelled — Client: {self._client.name} | "
            f"Service: {self._service.name}"
        )
        return True

    @property
    def client(self):
        return self._client

    @property
    def service(self):
        return self._service

    @property
    def duration(self):
        return self._duration

    @property
    def status(self):
        return self._status

    @property
    def final_cost(self):
        return self._final_cost

    def display_information(self):
        return (
            f"Reservation #{self.id} | Client: {self._client.name} | "
            f"Service: {self._service.name} | Duration: {self._duration}h | "
            f"Status: {self._status} | Cost: ${self._final_cost:,.2f}"
        )


# --- Management System ---
class ManagementSystem:
    SERVICE_TYPES = {
        "room": RoomService,
        "equipment": EquipmentService,
        "consulting": ConsultingService,
    }

    def __init__(self):
        self.clients = []
        self.services = []
        self.reservations = []
        register_log("===== SYSTEM STARTED — Software FJ =====")

    def register_client(self, name, email, phone):
        try:
            client = Client(name, email, phone)
        except (AttributeError, InvalidDataError) as error:
            register_log(f"Failed attempt to register client '{name}': {error}", "ERROR")
            if isinstance(error, InvalidDataError):
                raise
            raise InvalidDataError("Client fields must be strings") from error

        self.clients.append(client)
        register_log(f"Client registered: {client.name}")
        return client

    def register_service(self, service_type, *args):
        if not isinstance(service_type, str):
            error = InvalidDataError("Service type must be a string")
            register_log(f"Failed to register service: {error}", "ERROR")
            raise error
        service_class = self.SERVICE_TYPES.get(service_type)
        if service_class is None:
            error = InvalidDataError(f"Unknown service type: '{service_type}'")
            register_log(f"Failed to register service: {error}", "ERROR")
            raise error
        try:
            service = service_class(*args)
        except (TypeError, AttributeError, InvalidDataError) as error:
            register_log(f"Failed to register service: {error}", "ERROR")
            if isinstance(error, InvalidDataError):
                raise
            raise InvalidDataError(f"Invalid service data: {error}") from error
        self.services.append(service)
        register_log(f"Service registered: {service.name}")
        return service

    def create_reservation(self, client, service, duration):
        if client not in self.clients:
            raise InvalidDataError("Client is not registered in this system")
        if service not in self.services:
            raise InvalidDataError("Service is not registered in this system")
        try:
            reservation = Reservation(client, service, duration)
        except InvalidDataError as error:
            register_log(f"Failed to create reservation: {error}", "ERROR")
            raise
        self.reservations.append(reservation)
        register_log(
            f"Reservation created — Client: {client.name} | Service: {service.name}"
        )
        return reservation

# --- Execution & Test Suite ---

if __name__ == "__main__":
    print("=" * 65)
    print(" CLIENT & RESERVATION SYSTEM — SOFTWARE FJ — PHASE 4")
    print("=" * 65)
    system = ManagementSystem()

    print("\n" + "=" * 65)
    print(" 10 TEST OPERATIONS")
    print("=" * 65 + "\n")

    print("--- OPERATION 1: Register valid client ---")
    try:
        client1 = system.register_client("Maria Lopez", "maria@email.com", "3101234567")
        print(f"✅ {client1.display_information()}")
    except ManagementSystemError as error:
        print(f"❌ Error: {error}")

    print("\n--- OPERATION 2: Register client with invalid email ---")
    try:
        system.register_client("Carlos Perez", "invalid_email", "3209876543")
    except ManagementSystemError as error:
        print(f"❌ Error caught: {error}")

    print("\n--- OPERATION 3: Register second valid client ---")
    try:
        client3 = system.register_client("Juan Ramirez", "juan@email.com", "3151112223")
        print(f"✅ {client3.display_information()}")
    except ManagementSystemError as error:
        print(f"❌ Error: {error}")

    print("\n--- OPERATION 4: Create Room Service ---")
    try:
        meeting_room = system.register_service("room", "Meeting Room A", 50000, 10)
        print(f"✅ {meeting_room.description()}")
    except ManagementSystemError as error:
        print(f"❌ Error: {error}")

    print("\n--- OPERATION 5: Create Equipment Rental Service ---")
    try:
        projector = system.register_service(
            "equipment", "4K Projector", 25000, "High definition projector"
        )
        print(f"✅ {projector.description()}")
    except ManagementSystemError as error:
        print(f"❌ Error: {error}")

    print("\n--- OPERATION 6: Create Consulting Service ---")
    try:
        legal_consulting = system.register_service(
            "consulting", "Legal Consulting", 80000, "Dr. Ana Martinez"
        )
        print(f"✅ {legal_consulting.description()}")
    except ManagementSystemError as error:
        print(f"❌ Error: {error}")

    print("\n--- OPERATION 7: Create and confirm successful reservation ---")
    try:
        reservation1 = system.create_reservation(client1, meeting_room, 3)
        reservation1.confirm()
        print(f"✅ {reservation1.display_information()}")
    except ManagementSystemError as error:
        print(f"❌ Error: {error}")

    print("\n--- OPERATION 8: Attempt reservation with invalid duration ---")
    try:
        system.create_reservation(client3, projector, -2)
    except ManagementSystemError as error:
        print(f"❌ Error caught: {error}")

    print("\n--- OPERATION 9: Cancel a confirmed reservation ---")
    try:
        reservation1.cancel()
        print("✅ Reservation cancelled successfully")
    except ManagementSystemError as error:
        print(f"❌ Error: {error}")

    print("\n--- OPERATION 10: Attempt to cancel a pending reservation ---")
    try:
        reservation3 = system.create_reservation(client3, legal_consulting, 2)
        reservation3.cancel()
        print(f"✅ {reservation3.display_information()}")
    except ManagementSystemError as error:
        print(f"❌ Error caught: {error}")

    print("\n" + "=" * 65)
    print(" ALL TESTS COMPLETED ✅")
    print("=" * 65)
