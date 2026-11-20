class RailwayAdminstration:
    def __int__(self,admin_id, name, train_directory):
        self.admin_id = admin_id
        self.name = name
        self.train_directory = train_directory
        pass

    def add_trains(self, train_no, train_obj):
        if train_no in self.train_directory:
            return "Already Existed"
        else:
            self.train_directory[train_no] = train_obj

    def delete_train(self, train_no):
        try:
            del self.train_directory[train_no]
        except FileNotFoundError:
            return "No Such Train Present"

    
