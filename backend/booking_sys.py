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
    
    def seat_check(self, train_no, start_p, end_p, seats = 1, max_seat = 100):
        if self.seat_dir[self.train_dir.train_dir[train_no]][start_p] < max_seat and self.seat_dir[self.train_dir[train_no]][end_p] < max_seat :
            return True
        else: 
            return False
        

    def book_ticket(self, train_no, start_p, end_p, seats = 1):
        self.seat_dir.update_seats(self.train_dir.train_dir[train_no],start_p,end_p, seats)

    def cancel_ticket(self, train_no, start_p, end_p, seats = -1):
        self.seat_dir.update_seats(self.train_dir.train_dir[train_no],start_p,end_p, seats)


        



        
        
    