class Ticket_Directory:
    def __init__(self, passenger_obj, train_obj):
        self.ticket_dir = {}
        self.trian_obj = train_obj
        self.passenger_obj = passenger_obj
        pass

    def add_ticket(self):
        self.ticket_dir[self.passenger_obj] = self.trian_obj