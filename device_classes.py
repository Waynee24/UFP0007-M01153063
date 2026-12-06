class device:
    def __init__(self, device_id, name, location, connection):
        self.device_id = device_id
        self.name = name
        self.location = location
        self.connection = connection

    def displayinfo(self):
        print("\n================================")
        print("Device ID:", self.device_id)
        print("Name:", self.name)
        print("Location:", self.location)
        print("Connection:", "Online" if self.connection else "Offline")

    def alertcheck(self):
        alerts = []

        if not self.connection:
            alerts.append("Device is offline")

        return alerts    

###################################################################################
   
class computer(device):
    def __init__(self, device_id, name, location, connection, cpu_usage, cpu_temperature):
        super().__init__(device_id, name, location, connection)
        self.cpuusage = cpu_usage
        self.cputemp = cpu_temperature
        self.device_type = "computer"

    def displayinfo(self):
        super().displayinfo()
        print("Type: Computer")
        print("CPU Usage:", self.cpuusage, "%")
        print("CPU Temperature:", self.cputemp, "°C")

    def alertcheck(self):
        alerts = super().alertcheck()

        if self.connection:
            if self.cpuusage >= 90:
                alerts.append("High CPU Usage")

            if self.cputemp >=90:
                alerts.append("High CPU Temperature")

        return alerts

    def displayinfo(self):
        super().displayinfo()
        print("Type: Computer")

        if self.connection:
            print("CPU Usage:", self.cpuusage, "%")
            print("CPU Temperature:", self.cputemp, "°C")
        else:
            print("CPU Usage: [Unavailable]")
            print("CPU Temperature: [Unavailable]")

###################################################################################

class printer(device):
    def __init__(self, device_id, name, location, connection, paper, ink):
        super().__init__(device_id, name, location, connection)
        self.paper = paper
        self.ink = ink
        self.device_type = "printer"

    def displayinfo(self):
        super().displayinfo()
        print("Type: Printer")
        print("Paper Remaining:", self.paper, "sheets")
        print("Ink Level:", self.ink, "%")

    def alertcheck(self):
        alerts = super().alertcheck()

        if self.connection:
            if self.paper <= 10:
                alerts.append("Low Paper")

            if self.ink <=25:
                alerts.append("Low Ink")

        return alerts        

    def displayinfo(self):
        super().displayinfo()
        print("Type: Printer")

        if self.connection:
            print("Paper Remaining:", self.paper, "sheets")
            print("Ink/Toner Level:", self.ink, "%")
        else:
            print("Paper Remaining: [Unavailable]")
            print("Ink Level: [Unavailable]")

###################################################################################

class sensor(device):
    def __init__(self, device_id, name, location, connection, temperature):
        super().__init__(device_id, name, location, connection)
        self.temperature = temperature
        self.device_type = "sensor"

    def display_info(self):
        super().displayinfo()
        print("Type: Temperature Sensor")
        print("Room Temperature:", self.temperature, "°C")

    def alertcheck(self):
        alerts = super().alertcheck()

        if self.connection:
            if self.temperature >= 40:
                alerts.append("High Temperature")

            return alerts

    def displayinfo(self):
        super().displayinfo()
        print("Type: Temperature Sensor")

        if self.connection:
            print("Room Temperature:", self.temperature, "°C")
        else:
            print("Room Temperature: [Unavailable]")    