from math import sqrt

class Vector:
    def __init__(self, x, y):
        self.__x = x
        self.__y = y

    @property
    def x(self):
        return self.__x
    
    @x.setter
    def x(self, value):
        self.__x = value

    @property
    def y(self):
        return self.__y
    
    @y.setter
    def y(self, value):
        self.__y = value
    

    def __add__(self, other):
        x = self.__x + other.x
        y = self.__y + other.y
        return Vector(x, y)

    
    def __sub__(self,vec:'Vector'):
        return Vector((self.__x - vec.__x),(self.__y - vec.__y))
    
    def __mul__(self, k):
        return Vector(self.__x * k, self.__y * k)
    
    
    def __truediv__(self, k):
        if k == 0:
            raise ValueError
        else:
            return self * (1/k)
    
    def get_length(self):
        return sqrt(self.__x**2 + self.__y**2)

    def distance(self,vec:'Vector'):
        return (self - vec).get_length()
    
    def normalize_vector(self):
        magnitude = self.get_length()
        if magnitude == 0:
            raise ValueError("Kan ikke normalizere en nul vector.")
        return self / magnitude
 
    def dotProduct(self,vector):
        return (self.__x*vector.__x + self.__y*vector.__y)

    def limit(self,tallimit):
        magnitude = self.get_length()
        if magnitude < tallimit:
            return self
        return self.normalize_vector() * tallimit
              
    def __str__(self):
        return f"({self.__x}, {self.__y})"
    


