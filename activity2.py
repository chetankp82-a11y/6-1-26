from abc import ABC, abstractmethod
class animal(ABC):
    def move(self):
        pass
class human(animal):
    def move (self):
        print("I can walk and run")
class snake(animal):
    def move (self):
        print("I can crawl")
class owl(animal):
    def move (self):
        print("I can fly")
Jim = human()
Jim.move()
snake1 = snake()
snake1.move()
owl2 = owl()
owl2.move()      
        