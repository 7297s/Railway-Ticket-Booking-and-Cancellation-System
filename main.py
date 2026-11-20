class Passenger:
    def __int__(self,name,age,gender,mobile_no):
        self.name = name
        self.age = age
        self.gender = gender
        self.mobile_no = mobile_no
        self.passengers = {"Name":[],
                           "age":[],
                           "gender":[],
                           "mobile_no":[],
                           "status":[],
                           "status":[],

                           }

    def add_passenger(self,date = None, train_no = None,seat = None,status = None):
        self.passengers[self.name] = [self.age, self.gender,self.mobile_no,train_no,date,status,seat]

    def update_detail(self,attribute, val):
        
        pass

    def details(self):
        print(self.name)
        print(f"age = {self.passengers[self.name][0]}")
        print(f"gender = {self.passengers[self.name][1]}")
        print(f"status = {self.passengers[self.name][2]}")
        print(f"Mobile Number = {self.passengers[self.name][3]}")

class 
        