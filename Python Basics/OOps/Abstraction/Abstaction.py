from abc import ABC,abstractmethod
class Notification(ABC):
    @abstractmethod
    def Notify(self):
        pass
class mailnotification(Notification):
    def Notify(self):
        print("mail sent")
mail1=mailnotification()
mail1.Notify()