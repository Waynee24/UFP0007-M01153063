from storage import load_devices

devices = load_devices()


def display_devices():
    for d in devices:
        d.displayinfo()

        alerts = d.alertcheck()

        if alerts:
            for alert in alerts:
                print("WARNING:", alert)
        else:
            print("All systems normal")

    print("================================")

while True:
    print("\n================================")
    print("CAMPUS DEVICE MONITOR")
    print("================================")
    print("Total Devices:", len(devices))

    print("\n[1] Display all devices")
    print("[0] Exit")

    choice = input("\n Enter your choice: ")

    if choice == "1":
       display_devices()
       input("\nPress Enter to return to the main menu.")
       print("\n" * 10)

    elif choice == "0":
        print("Exiting Campus Device Monitor.")
        break

    else:
        print("Invalid choice. Please try again.")