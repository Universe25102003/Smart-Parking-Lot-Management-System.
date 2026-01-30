import datetime

# Parking slot manager
class ParkingLot:
    def __init__(self, total_slots=5):
        self.total_slots = total_slots
        self.slots = {}  # slot_no -> vehicle info
        self.revenue = 0

    def allocate_slot(self, vehicle_no, vehicle_type):
        # Find first free slot
        for slot in range(1, self.total_slots + 1):
            if slot not in self.slots:
                entry_time = datetime.datetime.now().replace(microsecond=0)
                self.slots[slot] = {
                    "vehicle_no": vehicle_no,
                    "type": vehicle_type,
                    "entry": entry_time,
                }
                print(f"✅ Vehicle {vehicle_no} ({vehicle_type}) allocated Slot {slot} at {entry_time}")
                return slot
        print("❌ No slots available!")
        return None

    def calculate_bill(self, entry_time, exit_time, vehicle_type):
        duration = (exit_time - entry_time).seconds // 3600 + 1  # round up hours
        # Pricing model
        if vehicle_type == "Bike":
            rate = 20
        elif vehicle_type == "Car":
            rate = 30
        elif vehicle_type == "EV":
            rate = 25
        else:  # Heavy vehicle
            rate = 50

        # First 2 hours fixed ₹50, then per-hour rate
        if duration <= 2:
            return 50
        else:
            return 50 + (duration - 2) * rate

    def exit_vehicle(self, slot):
        if slot in self.slots:
            vehicle = self.slots[slot]
            exit_time = datetime.datetime.now().replace(microsecond=0)
            charge = self.calculate_bill(vehicle["entry"], exit_time, vehicle["type"])
            self.revenue += charge

            print(f"\n🚗 Vehicle Exit Report")
            print("-" * 50)
            print(f"Slot: {slot}")
            print(f"Vehicle: {vehicle['vehicle_no']}")
            print(f"Type: {vehicle['type']}")
            print(f"Entry: {vehicle['entry']}")
            print(f"Exit: {exit_time}")
            print(f"Charge: ₹{charge}")
            print("-" * 50)

            del self.slots[slot]
        else:
            print("❌ Invalid slot or vehicle not found!")

    def daily_report(self):
        print("\n📊 Daily Revenue Report")
        print("=" * 50)
        print(f"Total Vehicles Parked: {self.total_slots - len(self.slots)}")
        print(f"Total Revenue: ₹{self.revenue}")
        print(f"Current Occupied Slots: {len(self.slots)}")
        print("=" * 50)


# ------------------- DEMO -------------------
lot = ParkingLot(total_slots=3)

# Vehicle entries
lot.allocate_slot("CG-15-AB-1234", "Car")
lot.allocate_slot("CG-16-CD-5678", "Bike")
lot.allocate_slot("CG-17-EF-9012", "EV")

# Simulate exits
lot.exit_vehicle(1)
lot.exit_vehicle(2)

# Daily summary
lot.daily_report()