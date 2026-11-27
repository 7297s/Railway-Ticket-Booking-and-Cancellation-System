class Route_and_Nodes:
    def __init__(self):
        # {(origin, deestinaition):{("a","b"):0, ("b","c"):0}}
        self.routes_s = {}
        self.routes = {}
        pass

    def get_route(self, origin, destination):
        return [x for x in self.routes if x[0] == origin and x[-1] == destination]

    def add_routes(self, routes_list = ["a","b","c","d"]):
        if self.routes_s[(routes_list[0],routes_list[-1])] not in self.routes_s:
            for i in range(len(routes_list) - 1):
                self.routes_s[(routes_list[0],routes_list[-1])][(routes_list[i], routes_list(i+1))] = 0
            return "Added"
        else:
            return "already present"
    
    

