class Train_Directory:
    def __init__(self):
        self.train_dir = {}

    def add_train(self, train_no, train_obj):
        self.train_dir[train_no] = train_obj

    def remove_train(self, train_no):
        del self.train_dir[train_no]
    
        