# 23. Notification System

# Abstract:

# Notification

# Derived:

# EmailNotification
# SMSNotification
# PushNotification
from abc import ABC,abstractmethod
class Notification(ABC):
    @abstractmethod
    def notification(self):
        pass

class EmailNotification(Notification):
    def notification(self):
        print("email notification.....")

class SMSNotification(Notification):
    def notification(self):
        print("sms notification.....")

class PushNotification(Notification):
    def notification(self):
        print("push notification.....")


obj = EmailNotification()
obj.notification()

obj2 = SMSNotification()
obj2.notification()

obj3 = PushNotification()
obj3.notification()