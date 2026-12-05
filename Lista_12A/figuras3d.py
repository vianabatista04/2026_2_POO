from abc import ABC,abstractmethod
import math

class Figura3D(ABC):
    def getVolume(self):
        pass

class Esfera(Figura3D):
    def __init__(self,raio):
        self.__r=raio
    def getVolume(self):
        return (4/3)*math.pi*(self.__r**3)

class Cubo(Figura3D):
    def __init__(self,lado):
        self.__l=lado
    def getVolume(self):
        return self.__l**3

e=Esfera(3)
print(f"Volume da Esfera: {e.getVolume():.2f}")
c=Cubo(3)
print(f"Volume do Cubo: {c.getVolume():.2f}")
    