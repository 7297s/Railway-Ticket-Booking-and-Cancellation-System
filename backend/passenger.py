class Passenger:
    def __init__(self, name, age, gender, train_no = None):
        self.name = name
        self.age = age
        self.gender = gender
        self.train_no = train_no

    def details(self):
        return [self.name, self.age, self.gender, self.train_no]

    