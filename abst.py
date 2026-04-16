from abc import ABC, abstractmethod

class Abts(ABC):
    def print(self, x):
        print("passed value is: ", x)
    @abstractmethod
    def task(self):
        print("We are inside abs class")
    
class test_class(Abts):
    def task(self):
        print("We are inside test_class task")

obj=test_class()

obj.task()
obj.print(100)