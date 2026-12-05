import math

class Retangulo:
    def __init__(self,b,h):
        self.__b=b
        self.__h=h

    def getBase(self):
        return self.__b

    def getAltura(self):
        return self.__h

    def calcArea(self):
        return self.__h*self.__b

    def calcDiagonal(self):
        return math.sqrt(self.__b**2 + self.__h**2)

    def ToString(self):
        return f"Base: {self.__b}, Altura: {self.__h}"

class Quadrado(Retangulo):
    def __init__(self,l):
        super().__init__(l,l)

    def ToString(self):
        return f"Lado: {self.getBase()}"

r=Retangulo(3,4)
print("Retângulo ->", r.ToString())
print("Área:", r.calcArea())
print("Diagonal:", r.calcDiagonal())
print()
q=Quadrado(5)
print("Quadrado ->", q.ToString())
print("Área:", q.calcArea())
print("Diagonal:", q.calcDiagonal())
