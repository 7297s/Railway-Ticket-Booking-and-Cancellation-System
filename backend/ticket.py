class Ticket:
    def __init__(self, ticket_id, passenger_obj, train_obj, origin, destination, fare, status):
        self.ticket_id = ticket_id
        self.passenger_obj = passenger_obj
        self.train_obj = train_obj
        self.origin = origin
        self.destination = destination
        self.fare = fare
        self.status = status
        pass
