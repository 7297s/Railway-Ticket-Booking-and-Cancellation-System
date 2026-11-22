class Route_and_Nodes:
    def __init__(self):
        # {(origin, deestinaition):{"a":0, "b":0}}
        self.routes = {}
        pass

    def get_route(self, orign, destination):
        return self.routes[(orign, destination)].copy()

    def add_routes(self, routes_list = ["a","b","c","d"]):
        if self.routes[(routes_list[0],routes_list[-1])] not in self.routes:
            for i in self.routes_list:
                self.routes[(routes_list[0],routes_list[-1])][i] = 0
            return "Added"
        else:
            return "already present"
    

