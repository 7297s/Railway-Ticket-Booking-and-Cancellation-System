class Ticket_Directory:
    def __init__(self):
        self.ticket_dir = {}
        pass

    def add_ticket(self, ticket_obj):
        self.ticket_dir[ticket_obj] = ticket_obj

    def show_ticket(self, ticket_id):
        for x in self.ticket_dir:
            if x.ticket_id == ticket_id:
                return x

    def delete_ticket(self, ticket_id):
        del self.ticket_dir[self.show_ticket(ticket_id)]
