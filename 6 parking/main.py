from datetime import datetime


class Car:
    def __init__(self, plate, entry_time):
        self.plate = plate
        self.entry_time = entry_time


def main():
    parked = {}

    while True:
        print("\nPARKING")
        print("1. Register car")
        print("2. Exit car")
        print("3. List cars")
        print("4. Quit")
        choice = input("Choose: ").strip()

        if choice == "1":
            plate = input("Plate: ").strip()
            if not plate:
                print("Plate cannot be empty.")
            elif plate in parked:
                print("That plate is already parked.")
            else:
                entry_time = datetime.now()
                parked[plate] = Car(plate, entry_time)
                print(f"Car registered at {entry_time:%Y-%m-%d %H:%M:%S}.")

        elif choice == "2":
            plate = input("Plate: ").strip()
            car = parked.get(plate)
            if car is None:
                print("Car not found.")
                continue

            exit_time = datetime.now()
            minutes = int((exit_time - car.entry_time).total_seconds() // 60)
            hours = (minutes + 59) // 60
            price = 20 + hours * 10
            if hours > 8:
                price = price * 80 // 100

            print(f"Exit time: {exit_time:%Y-%m-%d %H:%M:%S}")
            print(f"Parking time: {hours} hour(s)")
            print(f"Total: {price} toman")
            del parked[plate]

        elif choice == "3":
            if not parked:
                print("No cars parked.")
            for plate, car in parked.items():
                print(f"{plate} | entered {car.entry_time:%Y-%m-%d %H:%M:%S}")

        elif choice == "4":
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
