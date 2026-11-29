
class ParkingSlot:
    def __init__(self, slot_id, vehicle_type, distance):
        self.slot_id = slot_id
        self.vehicle_type = vehicle_type
        self.distance = distance
        self.occupied = False

    def status(self):


        if self.occupied:
            return "Occupied"
        return "Available"


# parking_slots = [
#     ParkingSlot("B1", "Bike", 4),
#     ParkingSlot("B2", "Bike", 10),
#     ParkingSlot("C1", "Car", 2),
#     ParkingSlot("C2", "Car", 7),
#     ParkingSlot("C3", "Car", 15),
#     ParkingSlot("BS1", "Bus", 20),
#     ParkingSlot("T1", "Truck", 25)
# ]

parking_slots = []

n = int(input("Enter number of parking slots: "))

for i in range(n):
    print(f"\nEnter details for Slot {i + 1}")

    slot_id = input("Enter Slot ID: ")
    vehicle_type = input("Enter Vehicle Type (Bike/Car/Bus/Truck): ")
    distance = int(input("Enter Distance from Entrance (in meters): "))

    parking_slots.append(ParkingSlot(slot_id, vehicle_type, distance))


def allocate_slot(vehicle):
    possible_slots = []

    for slot in parking_slots:
        if not slot.occupied and slot.vehicle_type == vehicle:
            possible_slots.append(slot)

    if len(possible_slots) == 0:
        return None

    best_slot = possible_slots[0]

    for slot in possible_slots:
        if slot.distance < best_slot.distance:
            best_slot = slot

    best_slot.occupied = True
    return best_slot


def release_slot(slot_id):
    for slot in parking_slots:
        if slot.slot_id.lower() == slot_id.lower():
            if slot.occupied:
                slot.occupied = False
                return True
            else:
                print("Slot is already empty.")
                return False

    print("Invalid Slot ID.")
    return False


def display_parking():
    print("\nPARKING STATUS")

    for slot in parking_slots:
        print("Slot:", slot.slot_id)
        print("Vehicle:", slot.vehicle_type)
        print("Distance:", slot.distance, "m")
        print("Status:", slot.status())
        print("--------------------")


def parking_statistics():
    total = len(parking_slots)
    occupied = 0

    for slot in parking_slots:
        if slot.occupied:
            occupied += 1

    print("\nTotal Slots:", total)
    print("Occupied Slots:", occupied)
    print("Available Slots:", total - occupied)


while True:
    print("\n========== SMART PARKING SYSTEM ==========")
    print("1. Park Vehicle")
    print("2. Vehicle Exit")
    print("3. Display Parking")
    print("4. Parking Statistics")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        print("\n1. Bike\n2. Car\n3. Bus\n4. Truck")

        vehicle_choice = input("Enter Vehicle Type: ")

        if vehicle_choice == "1":
            vehicle = "Bike"
        elif vehicle_choice == "2":
            vehicle = "Car"
        elif vehicle_choice == "3":
            vehicle = "Bus"
        elif vehicle_choice == "4":
            vehicle = "Truck"
        else:
            print("Invalid Vehicle Type.")
            continue

        slot = allocate_slot(vehicle)

        if slot is not None:
            print("Vehicle Parked Successfully!")
            print("Allocated Slot:", slot.slot_id)
            print("Distance:", slot.distance, "meters")
        else:
            print("No suitable parking slot available.")

    elif choice == "2":
        slot_id = input("Enter Slot ID: ")

        if release_slot(slot_id):
            print("Vehicle exited successfully.")

    elif choice == "3":
        display_parking()

    elif choice == "4":
        parking_statistics()

    elif choice == "5":
        print("Thank You!")
        break

    else:
        print("Invalid Choice.")
