from abc import ABC, abstractmethod
class jumps(ABC):
    def print(self.x):
        print("passed value:", x)
    
    @abstractmethod
    def task(self):
        print("We are inside Jumps class task method")

class tops(jumps):
    def task(self):
        print("We are inside tops class task method")

obj1 = tops()
obj1.task()
obj1.print(32)
        