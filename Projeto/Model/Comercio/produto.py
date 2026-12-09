class Produto:
    def __init__(self,id,descricao,preco,estoque,id_categoria=0,imagem=""):
        self.setId(id)
        self.setDesc(descricao)
        self.setPreco(preco)
        self.setEstq(estoque)
        self.setId_Cat(id_categoria)
        self.setImagem(imagem)
        
    def getId(self):
        return self.__id
    def setId(self,id):
        if id is None or id<0:
            raise ValueError("O ID não pode ser negativo!")
        self.__id=id
    
    def getDesc(self):
        return self.__desc
    def setDesc(self,descricao):
        if not descricao or descricao.strip()=="" :
            raise ValueError("A descrição não pode ser vazia!")
        self.__desc=descricao

    def getPreco(self):
        return self.__p
    def setPreco(self,preco):
        if preco is None or preco<=0:
            raise ValueError("O preço precisa ser um número maior que 0!")
        self.__p=preco
    
    def getEstq(self):
        return self.__e
    def setEstq(self,estoque):
        if not isinstance(estoque, int) or isinstance(estoque, bool) or estoque < 0:
            raise ValueError("O estoque precisa ser um número inteiro não negativo!")
        self.__e = estoque

    def getId_Cat(self):
        return self.__id_cat
    def setId_Cat(self,id_categoria):
        if id_categoria is not None and id_categoria<0:
            raise ValueError("O ID da categoria não pode ser negativo!")
        self.__id_cat=id_categoria

    def getImagem(self):
        return self.__imagem
    def setImagem(self,imagem):
        if imagem is None:
            self.__imagem= ""
        elif isinstance(imagem,str):
            self.__imagem=imagem
        else:
            raise ValueError("A imagem precisa ser um caminho ou URL válido!")

    def __str__(self):
        return (
            f"ID: {self.getId()} | "
            f"Descrição: {self.getDesc()} |"
            f"Preço: {self.getPreco()} |"
            f"Estoque: {self.getEstq()} |"
            f"Categoria: {self.getId_Cat()}|"
            f"Imagem: {self.getImagem()}"
        )
    
    def to_json(self):
        return {
            "id": self.__id,
            "descricao": self.__desc,
            "preco": self.__p,
            "estoque": self.__e,
            "id_categoria": self.__id_cat,
            "imagem": self.__imagem
        }

    @staticmethod
    def from_json(dic):
        return Produto(dic["id"],dic["descricao"], dic["preco"],dic["estoque"],dic.get("id_categoria",0), dic.get("imagem", ""))