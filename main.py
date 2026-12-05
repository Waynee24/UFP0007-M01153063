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

    print("================================")

def display_alerts():
    alert_count = 0

    print("\n========== ACTIVE ALERTS ==========")

    for a in devices:
        alerts = a.alertcheck()

        if alerts:
            print("\nDevice ID:", a.device_id)
            print("Name:", a.name)
            print("Location:", a.location)

            for alert in alerts:
                print("WARNING:", alert)
                alert_count += 1

    print("\n================================")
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

while True:
    print("\n================================")
    print("CAMPUS DEVICE MONITOR")
    print("================================")
    print("Total Devices:", len(devices))

    print("\n[1] Display all devices")
    print("[2] Display computers")
    print("[3] Display printers")
    print("[4] Display temperature sensors")
    print("[5] Display active alerts")
    print("[6] Search for a device")
    print("[0] Exit")

    choice = input("\n Enter your option: ")

    if choice == "1":
       display_devices("all")
       input("\nPress Enter to return to the main menu.")

    elif choice == "2":
        display_devices("computer")
        input("\nPress Enter to return to the main menu.")

    elif choice == "3":
        display_devices("printer")
        input("\nPress Enter to return to the main menu.")

    elif choice == "4":
        display_devices("sensor")
        input("\nPress Enter to return to the main menu.")

    elif choice == "5":
        display_alerts()
        input("\nPress Enter to return to the main menu.")

    elif choice == "6":
        search_device()
        input("\nPress Enter to return to the main menu.")

    elif choice == "0":
        print("Exiting Campus Device Monitor.")
        break

    else:
        print("Invalid choice. Please try again.")

