class Route_and_Nodes:
    def __init__(self):
        # {(origin, deestinaition):{("a","b"):0, ("b","c"):0}}
        self.routes = {}
        pass

    def get_route(self, orign, destination):
        return self.routes[(orign, destination)].copy()

    def add_routes(self, routes_list = ["a","b","c","d"]):
        if self.routes[(routes_list[0],routes_list[-1])] not in self.routes:
            for i in range(len(routes_list) - 1):
                self.routes[(routes_list[0],routes_list[-1])][(routes_list[i], routes_list(i+1))] = 0
            return "Added"
        else:
            return "already present"
    
    

