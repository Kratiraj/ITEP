# 13. Smart Device System
# Device
# SmartDevice(Device)
# SmartTV(SmartDevice)

# Add WiFi support.


class Device():
    def device_name(self):
        print("Device Name ")

class SmartDevice(Device):
    def smartdevice_name(self):
        print("These is smart device ")


class SmartTv(SmartDevice):
    def smartTV_name(self):
        print("These Is Smart TV")
        print("It has wifi Support")


obj = SmartTv()

obj.device_name()
obj.smartdevice_name()
obj.smartTV_name()