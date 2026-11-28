class seat_directory:
    def __init__(self,routes_dir):
        # # {train_obj:{("a","b"):0, ("b","c"):0}}
        self.seat_dir = {}
        self.routes_dir = routes_dir
        pass

    def add_train_seats(self,train_obj):
        self.seat_dir[train_obj] = {self.routes_dir[(train_obj.origin, train_obj.destination)]}

    def check_seat(self, train_no, start_s, stop_s, seats = 1):
        for x in self.seat_dir:
            if x.train_no == train_no:
                seat_no_check = False

                for i in self.seat_dir[x]:
                        if i[0] == start_s:
                            seat_no_check = True

                        if seat_no_check:
                            if self.seat_dir[x][i] > seats:
                                pass

                            else:
                                break
                            
                        if i[1] == stop_s:
                            break
                        
                else:
                    return False
                
                return True     

    def update_seats(self, train_obj, start_p, end_p, seats = 1):
        if self.check_seat(train_obj.train_no, start_p, end_p, seats):

            l = list(self.seat_dir[train_obj])
            for x in range(list(l.index(start_p), l.index(end_p))):
                t = self.seat_dir[train_obj][l[x]]

                if t+seats < 0:
                    return False
                else:
                    self.seat_dir[train_obj][l[x]] += seats
                
            return True
        
        else:
            return False

    
        

    

        