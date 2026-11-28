class Booking_System:
    def __init__(self, train_dir, routes, seat_dir, ticket_dir):
        self.train_dir = train_dir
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
    
    def seat_check(self, train_no, start_p, end_p, seats = 1):
        for i,x in enumerate(self.train_dir[train_no]):
            pass
        

    def book_ticket(self,train_no, passenger_obj, start_p, end_p, seats = 1):
        from uuid import uuid4
        from ticket import Ticket
        x = self.seat_dir.update_seats(self.train_dir.train_dir[train_no],start_p,end_p, seats)
        status = False
        if x:
            ticket_id = uuid4()
            ticket_obj = Ticket(ticket_id, passenger_obj, self.train_dir.train_dir[train_no], start_p, end_p, fare = 1000, status = True)
            self.ticket_dir.add_ticket(ticket_obj)
            return True
        
        return False
        
    def cancel_ticket(self, ticket_id, train_no, start_p, end_p, seats = -1):
        x = self.seat_dir.update_seats(self.train_dir.train_dir[train_no],start_p,end_p, seats)
        if x:
            self.ticket_dir.delete_ticket(ticket_id)


        



        
        
    