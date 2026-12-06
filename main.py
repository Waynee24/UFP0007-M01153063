import csv
from storage import load_devices, save_devices
from device_classes import computer, printer, sensor

try:
    devices = load_devices()

except FileNotFoundError:
    print("Error: Campus devices CSV file not found.")
    quit()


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

    print("--================================--")

def display_alerts():
    alert_count = 0

###################################################################################

    print("\n-============- [ACTIVE ALERTS] -============-")

    for a in devices:
        alerts = a.alertcheck()

        if alerts:
            print("\nDevice ID:", a.device_id)
            print("Name:", a.name)
            print("Location:", a.location)

            for alert in alerts:
                print("WARNING:", alert)
                alert_count += 1

    print("\n--================================--")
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

###################################################################################

def add_device():
    print("\n-============- [ADD DEVICE] -============-")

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

    name = input("Device Name: ").strip()
    location = input("Location: ").strip()

    if name == "" or location == "":
        print("Name and location cannot be empty.")
        return

    connection = True

    try:
        if device_type == "1":
            usage = int(input("CPU Usage (%): "))
            temperature = int(input("CPU Temperature (°C): "))

            b = computer(device_id, name, location,
                         connection, usage, temperature)

            if not 0 <= usage <= 100:
             print("CPU usage must be between 0 and 100.")
             return

            if not 0 <= temperature <= 120:
             print("Invalid CPU temperature.")
             return
        
        elif device_type == "2":
            paper = int(input("Paper Remaining: "))
            ink = int(input("Ink Level (%): "))

            b = printer(device_id, name, location,
                        connection, paper, ink)

            if paper < 0:
               print("Paper amount cannot be negative.")
               return

            if not 0 <= ink <= 100:
               print("Ink level must be between 0 and 100.")
               return    

        elif device_type == "3":
            temperature = int(input("Room Temperature (°C): "))

            b = sensor(device_id, name, location,
                       connection, temperature)

        if not -20 <= temperature <= 60:
             print("Invalid room temperature.")
             return
            

    except ValueError:
        print("Invalid value.")
        return

    devices.append(b)

    print("\nDevice added successfully.")

###################################################################################

def remove_device():
    print("\n-============- REMOVE DEVICE -============-")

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

###################################################################################

def modify_device():
    print("\n-============- MODIFY DEVICE -============-")

    device_id = input("Enter Device ID: ").strip()
    a = find_device(device_id)

    if a is None:
        print("Device not found.")
        return

    a.displayinfo()

    print("\n[1] Modify name")
    print("[2] Modify location")
    print("[3] Modify connection status")
    print("[4] Modify readings")
    print("[0] Cancel")

    choice = input("\nSelect an option: ")

    if choice == "1":
        name = input("New name: ").strip()

        if name == "":
            print("Name cannot be empty.")
            return

        a.name = name

    elif choice == "2":
        location = input("New location: ").strip()

        if location == "":
            print("Location cannot be empty.")
            return

        a.location = location

    elif choice == "3":
        connection = input("Connect device? (Y/N): ").lower()

        if connection == "y":
            a.connection = True
        elif connection == "n":
            a.connection = False
        else:
            print("Invalid input.")
            return

    elif choice == "4":
        try:
            if a.device_type == "computer":
                usage = int(input("New CPU usage (%): "))
                temperature = int(input("New CPU temperature (°C): "))

                if not 0 <= usage <= 100:
                    print("CPU usage must be between 0 and 100.")
                    return

                a.cpuusage = usage
                a.cputemp = temperature

            elif a.device_type == "printer":
                paper = int(input("New paper amount: "))
                ink = int(input("New ink level (%): "))

                if paper < 0 or not 0 <= ink <= 100:
                    print("Invalid paper or ink amount.")
                    return

                a.paper = paper
                a.ink = ink

            elif a.device_type == "sensor":
                a.temperature = int(input("New room temperature (°C): "))

        except ValueError:
            print("Invalid value.")
            return

    elif choice == "0":
        print("Modification cancelled.")
        return

    else:
        print("Invalid option.")
        return

    print("\nDevice modified successfully.")
    a.displayinfo()

###################################################################################

while True:
    print("\n-===============================-")
    print("[CAMPUS DEVICE MONITOR]")
    print("-===============================-")
    print("Total Devices:", len(devices))

    print("\n[1] Display all devices")
    print("[2] Display computers")
    print("[3] Display printers")
    print("[4] Display temperature sensors")
    print("[5] Display active alerts")
    print("[6] Search for a device")
    print("[7] Add a device")
    print("[8] Remove a device")
    print("[9] Modify a device")
    print("[0] Save and exit")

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

    elif choice == "7":
        add_device()
        input("\nPress Enter to return to the main menu.")

    elif choice == "8":
        remove_device()
        input("\nPress Enter to return to the main menu.")

    elif choice == "9":
        modify_device()
        input("\nPress Enter to return to the main menu.")

    elif choice == "0":
        confirm = input("\nDo you want to save your changes? (Y/N): ").strip().lower()

        if confirm == "y":
            save_devices(devices)
            print("All changes saved successfully.")
            print("Exiting Campus Device Monitor.")
            break

        elif confirm == "n":
              print("Exiting without saving.")
              break

        else:
            print("Invalid input. Returning to main menu.")

    else:
        print("Invalid choice. Please try again.")

