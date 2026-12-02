from device_classes import device, sensor, computer, printer

print("CAMPUS DEVICE MONITOR")

pc2 = computer("S001", "Pc machine thing", "Lab B", True, 95, 98)
pr2 = printer("S001", "Printer thingy", "Lab B", True, 9, 20)
s3 = sensor("S001", "Themometer", "Lab B", True, 95)

devices = [pc2, pr2, s3]

for a in devices:
    print("Devices:", a.name)
    print("Location:", a.location)

    alerts = a.alertcheck()

    if alerts:
        for alert in alerts:
            print("Warning:", alert)
    else:
        print("All devices are okay")