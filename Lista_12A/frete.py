class Frete:
    def __init__(self,distancia,peso):
        self.__d=distancia
        self.__p=peso

    def valorFrete(self):
        return self.__d*self.__p*0.01

    def ToString(self):
        return f"Distância: {self.__d}, Peso: {self.__p}"

class FreteExpresso(Frete):
    def __init__(self,d,p,s):
        super().__init__(d,p)
        self.__s=s

    def valorFrete(self):
        return (super().valorFrete()*2)+(1/100)*self.__s

    def ToString(self):
        return f"{super().ToString()}, Seguro: {self.__s}"

f=Frete(285,12.5)
print("Frete ->", f.ToString())
print(f"Valor do Frete: R$ {f.valorFrete():.2f}")
print()
fe=FreteExpresso(1450,34.8,2800)
print("Frete ->", fe.ToString())
print(f"Valor do Frete Expresso: R$ {fe.valorFrete():.2f}")
