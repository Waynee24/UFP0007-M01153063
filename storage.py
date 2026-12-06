import csv
from device_classes import computer, printer, sensor

###################################################################################

def load_devices():
    devices = []

    with open("campus_devices.csv", "r") as file:
        reader = csv.DictReader(file, skipinitialspace=True)

        for row in reader:
            device_id = row["device_id"]
            name = row["name"]
            location = row["location"]
            connection = row["connection"].strip() == "True"
            device_type = row["type"].strip()

            if device_type == "computer":
                a = computer(
                    device_id, name, location, connection,
                    int(row["usage"]),
                    int(row["temperature"])
                )

            elif device_type == "printer":
                a = printer(
                    device_id, name, location, connection,
                    int(row["paper"]),
                    int(row["ink"])
                )

            elif device_type == "sensor":
                a = sensor(
                    device_id, name, location, connection,
                    int(row["temperature"])
                )

            else:
                continue

            devices.append(a)

    return devices

###################################################################################

def save_devices(devices):
    with open("campus_devices.csv", "w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow([
            "device_id", "name", "type", "location",
            "temperature", "usage", "paper", "ink", "connection"
        ])

        for a in devices:
            temperature = ""
            usage = ""
            paper = ""
            ink = ""

            if a.device_type == "computer":
                temperature = a.cputemp
                usage = a.cpuusage

            elif a.device_type == "printer":
                paper = a.paper
                ink = a.ink

            elif a.device_type == "sensor":
                temperature = a.temperature

            writer.writerow([
                a.device_id,
                a.name,
                a.device_type,
                a.location,
                temperature,
                usage,
                paper,
                ink,
                a.connection
            ])