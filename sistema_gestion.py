# ==========================================================
# CLIENT, SERVICE AND RESERVATION MANAGEMENT SYSTEM
# Company: Software FJ
# Phase 4 — Programming 213023A_2204 — UNAD
# Developed by: Walter Oswaldo Galvis Castellanos
# ==========================================================

from abc import ABC, abstractmethod
from datetime import datetime

def register_log(message, log_type="INFO"):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_line = f"[{timestamp}] [{log_type}] {message}\n"
    with open("registro_eventos.txt", "a", encoding="utf-8") as file:
        file.write(log_line)
    print(log_line.strip())

class SystemError(Exception):
    pass

class InvalidDataError(SystemError):
    pass

class InvalidReservationError(SystemError):
    pass

class ServiceNotAvailableError(SystemError):
    pass

class Entity(ABC):
    counter = 0
    def __init__(self):
        Entity.counter += 1
        self._id = Entity.counter
    @property
    def id(self):
        return self._id
    @abstractmethod
    def display_information(self):
        pass

class Client(Entity):
    def __init__(self, name, email, phone):
        super().__init__()
        self._name = name.strip()
        self._email = email.strip()
        self._phone = phone.strip()
        self._validate_data()
    def _validate_data(self):
        if len(self._name) < 2:
            raise InvalidDataError("Name must have at least 2 characters")
        if "@" not in self._email or "." not in self._email:
            raise InvalidDataError("Email does not have a valid format")
        if len(self._phone) < 7:
            raise InvalidDataError("Phone number must have at least 7 digits")
    @property
    def name(self): return self._name
    @property
    def email(self): return self._email
    @property
    def phone(self): return self._phone
    def display_information(self):
        return f"Client #{self.id}: {self.name} | Email: {self.email} | Phone: {self.phone}"

class Service(ABC):
    def __init__(self, name, base_price, available=True):
        self._name = name
        self._base_price = base_price
        self._available = available
    @property
    def name(self): return self._name
    @property
    def base_price(self): return self._base_price
    @property
    def available(self): return self._available
    @abstractmethod
    def calculate_cost(self, duration=1, discount=0):
        pass
    @abstractmethod
    def description(self):
        pass
    def set_availability(self, status):
        self._available = status

class RoomService(Service):
    def __init__(self, name, base_price, capacity, available=True):
        super().__init__(name, base_price, available)
        self._capacity = capacity
    def calculate_cost(self, duration=1, discount=0):
        if duration <= 0:
            raise InvalidDataError("Duration must be greater than zero hours")
        cost = self._base_price * duration
        if discount > 0:
            cost = cost * (1 - discount / 100)
        return cost
    def description(self):
        return f"Room: '{self.name}' — Capacity: {self._capacity} people — Base price: ${self.base_price:,}"

class EquipmentService(Service):
    def __init__(self, name, base_price, equipment_type, available=True):
        super().__init__(name, base_price, available)
        self._equipment_type = equipment_type
    def calculate_cost(self, duration=1, discount=0):
        if duration <= 0:
            raise InvalidDataError("Duration must be greater than zero hours")
        cost = self._base_price * duration * 1.10
        if discount > 0:
            cost = cost * (1 - discount / 100)
        return cost
    def description(self):
        return f"Equipment: '{self.name}' — Type: {self._equipment_type} — Base price: ${self.base_price:,}"

class ConsultingService(Service):
    def __init__(self, name, base_price, consultant, available=True):
        super().__init__(name, base_price, available)
        self._consultant = consultant
    def calculate_cost(self, duration=1, discount=0):
        if duration <= 0:
            raise InvalidDataError("Duration must be greater than zero hours")
        cost = self._base_price * duration * 1.19
        if discount > 0:
            cost = cost * (1 - discount / 100)
        return cost
    def description(self):
        return f"Consulting: '{self.name}' — Consultant: {self._consultant} — Base price: ${self.base_price:,}"

class Reservation(Entity):
    STATUS_PENDING = "Pending"
    STATUS_CONFIRMED = "Confirmed"
    STATUS_CANCELLED = "Cancelled"
    def __init__(self, client, service, duration):
        super().__init__()
        self._client = client
        self._service = service
        self._duration = duration
        self._status = Reservation.STATUS_PENDING
        self._final_cost = 0
    def confirm(self, discount=0):
        try:
            if not self._service.available:
                raise ServiceNotAvailableError(f"The service '{self._service.name}' is not available")
            if self._duration <= 0:
                raise InvalidDataError("Duration must be greater than zero hours")
        except ServiceNotAvailableError as original_error:
            register_log(f"Confirmation failed: {original_error}", "ERROR")
            raise InvalidReservationError(f"Could not confirm: {original_error}") from original_error
        else:
            self._final_cost = self._service.calculate_cost(self._duration, discount)
            self._status = Reservation.STATUS_CONFIRMED
            register_log(f"Reservation confirmed — Client: {self._client.name} | Service: {self._service.name} | Cost: ${self._final_cost:,.2f}")
            return True
        finally:
            register_log(f"Process finished for Reservation #{self.id}", "INFO")
    def cancel(self):
        try:
            if self._status != Reservation.STATUS_CONFIRMED:
                raise InvalidReservationError("Only confirmed reservations can be cancelled")
        except InvalidReservationError as error:
            register_log(f"Cancellation failed: {error}", "ERROR")
            raise
        else:
            self._status = Reservation.STATUS_CANCELLED
            register_log(f"Reservation cancelled — Client: {self._client.name} | Service: {self._service.name}")
            return True
    def display_information(self):
        return f"Reservation #{self.id} | Client: {self._client.name} | Service: {self._service.name} | Duration: {self._duration}h | Status: {self._status} | Cost: ${self._final_cost:,.2f}"

class ManagementSystem:
    def __init__(self):
        self.clients = []
        self.services = []
        self.reservations = []
        register_log("===== SYSTEM STARTED — Software FJ =====")
    def register_client(self, name, email, phone):
        try:
            new_client = Client(name, email, phone)
        except InvalidDataError as error:
            register_log(f"Failed attempt to register client '{name}': {error}", "ERROR")
            raise
        else:
            self.clients.append(new_client)
            register_log(f"Client registered: {new_client.name}")
            return new_client
    def register_service(self, service_type, *args):
        try:
            if service_type == "room":
                service = RoomService(*args)
            elif service_type == "equipment":
                service = EquipmentService(*args)
            elif service_type == "consulting":
                service = ConsultingService(*args)
            else:
                raise InvalidDataError(f"Unknown service type: '{service_type}'")
        except Exception as error:
            register_log(f"Failed to register service: {error}", "ERROR")
            raise
        else:
            self.services.append(service)
            register_log(f"Service registered: {service.name}")
            return service
    def create_reservation(self, client, service, duration):
        reservation = Reservation(client, service, duration)
        self.reservations.append(reservation)
        register_log(f"Reservation created — Client: {client.name} | Service: {service.name}")
        return reservation

if __name__ == "__main__":
    print("=" * 65)
    print("      CLIENT & RESERVATION SYSTEM — SOFTWARE FJ — PHASE 4")
    print("=" * 65)
    system = ManagementSystem()
    print("\n" + "=" * 65)
    print("    10 TEST OPERATIONS")
    print("=" * 65 + "\n")

    print("--- OPERATION 1: Register valid client ---")
    try:
        client1 = system.register_client("Maria Lopez", "maria@email.com", "3101234567")
        print(f"✅ {client1.display_information()}")
    except SystemError as error:
        print(f"❌ Error: {error}")

    print("\n--- OPERATION 2: Register client with invalid email ---")
    try:
        client2 = system.register_client("Carlos Perez", "invalid_email", "3209876543")
        print(f"✅ {client2.display_information()}")
    except SystemError as error:
        print(f"❌ Error caught: {error}")

    print("\n--- OPERATION 3: Register second valid client ---")
    try:
        client3 = system.register_client("Juan Ramirez", "juan@email.com", "3151112223")
        print(f"✅ {client3.display_information()}")
    except SystemError as error:
        print(f"❌ Error: {error}")

    print("\n--- OPERATION 4: Create Room Service ---")
    try:
        meeting_room = system.register_service("room", "Meeting Room A", 50000, 10)
        print(f"✅ {meeting_room.description()}")
    except SystemError as error:
        print(f"❌ Error: {error}")

    print("\n--- OPERATION 5: Create Equipment Rental Service ---")
    try:
        projector = system.register_service("equipment", "4K Projector", 25000, "High definition projector")
        print(f"✅ {projector.description()}")
    except SystemError as error:
        print(f"❌ Error: {error}")

    print("\n--- OPERATION 6: Create Consulting Service ---")
    try:
        legal_consulting = system.register_service("consulting", "Legal Consulting", 80000, "Dr. Ana Martinez")
        print(f"✅ {legal_consulting.description()}")
    except SystemError as error:
        print(f"❌ Error: {error}")

    print("\n--- OPERATION 7: Create and confirm successful reservation ---")
    try:
        reservation1 = system.create_reservation(client1, meeting_room, 3)
        reservation1.confirm()
        print(f"✅ {reservation1.display_information()}")
    except SystemError as error:
        print(f"❌ Error: {error}")

    print("\n--- OPERATION 8: Attempt reservation with invalid duration ---")
    try:
        reservation2 = system.create_reservation(client3, projector, -2)
        reservation2.confirm()
        print(f"✅ {reservation2.display_information()}")
    except SystemError as error:
        print(f"❌ Error caught: {error}")

    print("\n--- OPERATION 9: Cancel a confirmed reservation ---")
    try:
        reservation1.cancel()
        print(f"✅ Reservation cancelled successfully")
    except SystemError as error:
        print(f"❌ Error: {error}")

    print("\n--- OPERATION 10: Attempt to cancel a pending reservation ---")
    try:
        reservation3 = system.create_reservation(client3, legal_consulting, 2)
        reservation3.cancel()
        print(f"✅ {reservation3.display_information()}")
    except SystemError as error:
        print(f"❌ Error caught: {error}")

    print("\n" + "=" * 65)
    print("    ALL TESTS COMPLETED ✅")
    print("=" * 65)
