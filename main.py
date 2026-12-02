from device_classes import device, sensor, computer, printer

print("CAMPUS DEVICE MONITOR")

pc2 = computer("S001", "Pc machine thing", "Lab B", True, 95, 98)
pr2 = printer("S001", "Printer thingy", "Lab B", True, 9, 20)
s3 = sensor("S001", "Themometer", "Lab B", True, 95)

print("Computer Alert")
print(pc2.alertcheck())
print(pr2.alertcheck())
print(s3.alertcheck())