class Booking_System:
    def __init__(self, train_dir, passenger_obj, routes):
        self.train_dir = train_dir
        self.passenger_obj = passenger_obj
        self.routes = routes
        pass

    def search_train(self, origin, destination,):
        dist = []
        for i,x in enumerate(self.routes):
            if (origin in x) and (destination in x):
                dist.append((abs(x.index(origin)-x.index(destination)), i))
        try:
            return min(dist, key=lambda x:x[0])[1]
        except IndexError:
            return "No Such route possible"

    def seat_check(self, train_no):
        
        
    