class Categoria:
    def __init__(self,id,descricao):
        self.setId(id)
        self.setDesc(descricao)

    def getId(self):
        return self.__id
    def setId(self,id):
        if id is None or id<0:
            raise ValueError("O ID precisa ser um número maior que 0!")
        self.__id=id

    def getDesc(self):
        return self.__desc
    def setDesc(self,descricao):
        if not descricao or descricao.strip()=="":
            raise ValueError("A descrição não pode ser vazia!")
        self.__desc=descricao

    def __str__(self):
        return f"ID: {self.getId()} | Descrição: {self.getDesc()} "
    
    def to_json(self):
        return {
            "id": self.__id, 
            "descricao": self.__desc
            }

    @staticmethod
    def from_json(dic):
        return Categoria(dic["id"],dic["descricao"])