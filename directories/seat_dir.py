class seat_directory:
    def __init__(self):
        # {train_obj : [total_Seat, cnf_seats, waitlist]}
        self.seat_dir = {}
        pass

    def add_train(self, train_obj, total_seat = 100, cnf_seat = 0, waitlist = 0):
        self.seat_dir[train_obj] = [total_seat, cnf_seat, waitlist]

    def update_seat(self, train_obj, seats = 1):
        if self.seat_dir[train_obj][0] == self.seat_dir[train_obj][1] + seats :
            self.seat_dir[train_obj][2] += seats
            return "Ticket is added to Waitlist"
        else:
            self.seat_dir[train_obj][1] += seats
            return "Done"

        