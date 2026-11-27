class Train:
    def __init__(self, train_no, origin, destination, arival_time, departure_time ,route ,capacity):
        self.train_no = train_no
        self.origin = origin
        self.destinaiton = destination
        self.arival_time = arival_time
        self.departure_time = departure_time
        self.route = route
        self.capacity = capacity
        pass

    def display(self):
        return [self.train_no, self.origin, self.destinaiton, self.arival_time, self.departure_time ,self.route]

    def get_route(self):
        return self.route

    def get_station_index(self, station):
        return self.route.index(station)

    

    