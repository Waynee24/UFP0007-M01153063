from storage import load_devices
from device_classes import computer, printer, sensor

devices = load_devices()


def display_devices(device_type="all"):
    for d in devices:
        if device_type == "all" or d.device_type == device_type:
            d.displayinfo()

            alerts = d.alertcheck()

            if alerts:
                for alert in alerts:
                    print("WARNING:", alert)
            else:
                print("All systems normal")

    print("-------------------------------")

def display_alerts():
    alert_count = 0

    print("\n-------------- [ACTIVE ALERTS] --------------")

    for a in devices:
        alerts = a.alertcheck()

        if alerts:
            print("\nDevice ID:", a.device_id)
            print("Name:", a.name)
            print("Location:", a.location)

            for alert in alerts:
                print("WARNING:", alert)
                alert_count += 1

    print("\n--------------------------")
    print("Total Active Alerts:", alert_count)

    if alert_count == 0:
        print("All systems normal")

def find_device(device_id):
    for a in devices:
        if a.device_id.lower() == device_id.lower():
            return a

    return None

def search_device():
    device_id = input("\nEnter Device ID: ").strip()

    d = find_device(device_id)

    if d is not None:
        d.displayinfo()

        alerts = d.alertcheck()

        if alerts:
            for alert in alerts:
                print("WARNING:", alert)
        else:
            print("All systems normal")

    else:
        print("Device not found.")

def add_device():
    print("\n-------------- [ADD DEVICE] --------------")

    print("[1] Computer")
    print("[2] Printer")
    print("[3] Temperature Sensor")

    device_type = input("Select device type: ")

    if device_type not in ["1", "2", "3"]:
        print("Invalid device type.")
        return

    device_id = input("Device ID: ").strip()

    if device_id == "":
        print("Device ID cannot be empty.")
        return

    if find_device(device_id) is not None:
        print("Device ID already exists.")
        return

    name = input("Device Name: ")
    location = input("Location: ")

    connection = True

    try:
        if device_type == "1":
            usage = int(input("CPU Usage (%): "))
            temperature = int(input("CPU Temperature (°C): "))

            b = computer(device_id, name, location,
                         connection, usage, temperature)

        elif device_type == "2":
            paper = int(input("Paper Remaining: "))
            ink = int(input("Ink Level (%): "))

            b = printer(device_id, name, location,
                        connection, paper, ink)

        elif device_type == "3":
            temperature = int(input("Room Temperature (°C): "))

            b = sensor(device_id, name, location,
                       connection, temperature)

    except ValueError:
        print("Invalid value.")
        return

    devices.append(b)

    print("\nDevice added successfully.")

def remove_device():
    print("\n--------------REMOVE DEVICE --------------")

    device_id = input("Enter Device ID: ").strip()

    a = find_device(device_id)

    if a is not None:
        a.displayinfo()

        confirm = input("\nAre you sure you want to remove this device? (Y/N): ")

        if confirm.lower() == "y":
            devices.remove(a)
            print("\nDevice removed successfully.")
        else:
            print("\nRemoval cancelled.")

    else:
        print("Device not found.")

while True:
    print("\n----------------------------------")
    print("[CAMPUS DEVICE MONITOR]")
    print("----------------------------------")
    print("Total Devices:", len(devices))

    print("\n[1] Display all devices")
    print("[2] Display computers")
    print("[3] Display printers")
    print("[4] Display temperature sensors")
    print("[5] Display active alerts")
    print("[6] Search for a device")
    print("[7] Add a device")
    print("[8] Remove a device")
    print("[0] Exit")

    choice = input("\n Enter your option: ")

    if choice == "1":
       display_devices("all")
       input("\nPress Enter to return to the main menu...")

    elif choice == "2":
        display_devices("computer")
        input("\nPress Enter to return to the main menu...")

    elif choice == "3":
        display_devices("printer")
        input("\nPress Enter to return to the main menu...")

    elif choice == "4":
        display_devices("sensor")
        input("\nPress Enter to return to the main menu...")

    elif choice == "5":
        display_alerts()
        input("\nPress Enter to return to the main menu...")

    elif choice == "6":
        search_device()
        input("\nPress Enter to return to the main menu...")

    elif choice == "7":
        add_device()
        input("\nPress Enter to return to the main menu...")

    elif choice == "8":
        remove_device()
        input("\nPress Enter to return to the main menu...")

    elif choice == "0":
        print("Exiting Campus Device Monitor...")
        break

    else:
        print("Invalid choice. Please try again...")

