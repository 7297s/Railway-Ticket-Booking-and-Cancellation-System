class seat_directory:
    def __init__(self,routes_dir):
        # {train_obj : [total_Seat, cnf_seats, waitlist]}
        self.seat_dir = {}
        self.routes_dir = routes_dir
        pass

    def add_seats(self, train_obj, total_seat = 100, cnf_seat = 0, waitlist = 0):
        self.seat_dir[train_obj] = [total_seat, cnf_seat, waitlist]

    def update_seats(self, train_obj, seats = 1):
        if self.seat_dir[train_obj][0] == self.seat_dir[train_obj][1] + seats :
            self.seat_dir[train_obj][2] += seats
            return "Ticket is added to Waitlist"
        else:
            self.seat_dir[train_obj][1] += seats
            return "Done"