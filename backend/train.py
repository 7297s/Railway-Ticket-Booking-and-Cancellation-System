class Train:
    def __init__(self, train_no, origin, destination, arival_time, departure_time):
        self.train_no = train_no
        self.origin = origin
        self.destinaiton = destination
        self.arival_time = arival_time
        self.departure_time = departure_time
        pass

    def display(self):
        return [self.train_no, self.origin, self.destinaiton, self.arival_time, self.departure_time]

    