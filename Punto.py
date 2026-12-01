class Punto:
    def __init__(self,x,y):
        self.x=x
        self.y=y
        self.contador = 0
    
    def __repr__(self):
        return f"Punto({self.x}, {self.y},{self.contador})"
    

