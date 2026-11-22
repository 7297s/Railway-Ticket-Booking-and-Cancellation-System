class Route_and_Nodes:
    def __init__(self):
        # {(origin, deestinaition):{"a":0, "b":0}}
        self.routes = {}
        pass

    def get_route(self, orign, destination):
        return self.routes[(orign, destination)]