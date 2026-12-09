class VendaItem:
    def __init__(self,id,qtd,preco,id_venda=0,id_produto=0):
        self.setId(id)
        self.setQtd(qtd)
        self.setPreco(preco)
        self.setId_V(id_venda)
        self.setId_P(id_produto)
        
    def getId(self):
        return self.__id
    def setId(self,id):
        if id is None or id<0:
            raise ValueError("O ID não pode ser negativo!")
        self.__id=id
    
    def getQtd(self):
        return self.__qtd
    def setQtd(self,qtd):
        if not isinstance(qtd, int) or isinstance(qtd, bool) or qtd <= 0:
            raise ValueError("A quantidade precisa ser um número inteiro maior que 0!")
        self.__qtd = qtd

    def getPreco(self):
        return self.__p
    def setPreco(self,preco):
        if preco is None or preco<=0:
            raise ValueError("O preço não pode ser menor ou igual a 0!")
        self.__p=preco
    
    def getId_V(self):
        return self.__id_v
    def setId_V(self,id_venda):
        if id_venda is not None and id_venda<0:
            raise ValueError("O ID da venda não pode ser negativo!")
        self.__id_v=id_venda

    def getId_P(self):
        return self.__id_p
    def setId_P(self,id_produto):
        if id_produto is not None and id_produto<0:
            raise ValueError("O ID do produto não pode ser negativo!")
        self.__id_p=id_produto
    
    def __str__(self):
        return f"ID: {self.getId()} | Quantidade: {self.getQtd()} | Preço: {self.getPreco()} | Venda: {self.getId_V()} | Produto: {self.getId_P()}"
    
    def to_json(self):
        return {
            "id": self.__id,
            "qtd": self.__qtd,
            "preco": self.__p,
            "id_venda": self.__id_v,
            "id_produto": self.__id_p
        }

    @staticmethod
    def from_json(dic):
        return VendaItem(
            dic["id"],
            dic["qtd"],
            dic["preco"],
            dic.get("id_venda", 0),
            dic.get("id_produto", 0)
        )
