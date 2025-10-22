class Engine:
    def start(self):
        print "엔진 시동 걸림"

class Tire:
    def roll(self):
        print "타이어 굴러감"

class Car:
    def __init__(self):
        self.engine = Engine()
        self.tire = Tire()

    def drive(self):
        self.engine.start()
        self.tire.roll()
        print "자동차 출발!"

mycar = Car()
mycar.drive()
