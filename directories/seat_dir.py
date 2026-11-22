class seat_directory:
    def __init__(self,routes_dir):
        # {train_obj : [total_Seat, cnf_seats, waitlist]}
        self.seat_dir = {}
        self.routes_dir = routes_dir
        pass

    def add_train_seats(self,train_obj):
        self.seat_dir[train_obj] = {self.routes_dir[(train_obj.origin, train_obj.destination)]}

    def update_seats(self, train_obj, start_p, end_p, seats = 1):
        l = list(self.seat_dir[train_obj])
        for x in range(list(l.index(start_p), l.index(end_p))):
            self.seat_dir[train_obj][l[x]] += 1

    

        