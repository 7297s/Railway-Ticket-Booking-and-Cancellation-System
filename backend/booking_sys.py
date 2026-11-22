class Booking_System:
    def __init__(self, train_dir, passenger_obj, routes, seat_dir, ticket_dir):
        self.train_dir = train_dir
        self.passenger_obj = passenger_obj
        self.routes = routes
        self.seat_dir = seat_dir
        self.ticket_dir = ticket_dir
        pass

    def search_train(self, origin, destination):
        dist = []
        for i,x in enumerate(self.routes):
            if (origin in x) and (destination in x):
                dist.append((abs(x.index(origin)-x.index(destination)), i))
        try:
            return min(dist, key=lambda x:x[0])[1]
        except IndexError:
            return "No Such route possible"
    
    def seat_check(self, train_no):
        try:
            for x in self.seat_dir.seat_dir:
                if x.train_no == train_no:
                    if x[train_no][1] != 0:
                        return True
                    else:
                        return False
            else:
                return "No Such Train"
        except IndexError:
            return "Error"

    def book_ticket(self,train_obj):
        if self.seat_check(train_obj.train_no):
            self.seat_dir.update_seat(train_obj)
            

        
        pass

    def cancel_ticket(self):
        pass


        



        
        
    