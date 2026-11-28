class RailwayAdminstration:
    def __init__(self,admin_id, name, train_directory):
        self.admin_id = admin_id
        self.name = name
        self.train_directory = train_directory
        pass

    def add_trains(self, train_no, train_obj):
        if train_no in self.train_directory.train_dir():
            return "Already Existed"
        else:
            self.train_directory.add_train(train_no, train_obj)
            

    def delete_train(self, train_no):
        try:
            self.train_directory.remove_train(train_no)
        except KeyError:
            return "No Such Train Present"

    
