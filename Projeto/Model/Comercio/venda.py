import datetime

class Venda:
    def __init__(self,id,data=None,carrinho=True,total=0.0,id_cliente=0,id_entregador=0,situacao="Pedido realizado"):
        self.setId(id)
        if data is None: 
            data=datetime.datetime.now().strftime("%d/%m/%Y")
        self.setD(data)
        self.setC(carrinho)
        self.setT(total)
        self.setId_C(id_cliente)
        self.setId_E(id_entregador)
        self.setSituacao(situacao)
        
    def getId(self):
        return self.__id
    def setId(self,id):
        if id is None or id<0:
            raise ValueError("O ID não pode ser negativo!")
        self.__id=id
    
    def getD(self):
        return self.__d
    def setD(self,data):
        if not data:
            raise ValueError("A data não pode ser vazia!")
        if isinstance(data,datetime.datetime):
            data_convertida=data.date()
        elif isinstance(data,datetime.date):
            data_convertida=data
        elif isinstance(data,str) and data.strip()!="":
            try:
                data_convertida=datetime.datetime.strptime(data.strip(),"%d/%m/%Y").date()
            except(ValueError):
                raise ValueError("Data Inválida! Digite no formato DD/MM/AAAA")
        else:
            raise TypeError("Formato de dado inválido para data.")
        if data_convertida>datetime.date.today():
            raise ValueError("A data não pode ser futura!")
        self.__d=data_convertida

    def getC(self):
        return self.__c
    def setC(self,carrinho):
        if not isinstance(carrinho,bool):
            raise ValueError("O carrinho precisa ser True ou False!")
        self.__c=carrinho
    
    def getT(self):
        return self.__t
    def setT(self,total):
        if total is None or total<0:
            raise ValueError("O total não pode ser menor que 0!")
        self.__t=total

    def getId_C(self):
        return self.__id_c
    def setId_C(self,id_cliente):
        if id_cliente is not None and id_cliente<0:
            raise ValueError("O ID do cliente não pode ser negativo!")
        self.__id_c=id_cliente
    
    def getId_E(self):
        return self.__id_e
    def setId_E(self,id_entregador):
        if id_entregador is not None and id_entregador<0:
            raise ValueError("O ID do entregador não pode ser negativo!")
        self.__id_e=id_entregador if id_entregador is not None else 0

    def getSituacao(self):
        return self.__s
    def setSituacao(self,situacao):
        situacao_validas=["Pedido realizado", "Pedido enviado", "Pedido entregue"]
        if situacao not in situacao_validas:
            raise ValueError(f"Situação Inválida! Escolha entre: {', '.join(situacao_validas)}")
        self.__s=situacao
    
    def __str__(self):
        data_f=self.getD().strftime("%d/%m/%Y") if self.getD() else ""
        return f"ID: {self.getId()} | Data: {data_f} | Total: {self.getT()} | Situação: {self.getSituacao()}"
    
    def to_json(self):
        return {
            "id": self.__id,
            "data": self.__d.strftime("%d/%m/%Y"),
            "carrinho": self.__c,
            "total": self.__t,
            "id_cliente": self.__id_c,
            "id_entregador": self.__id_e,
            "situacao": self.__s
        }

    @staticmethod
    def from_json(dic):
        return Venda(
            dic["id"],
            dic["data"],
            dic["carrinho"],
            dic["total"],
            dic.get("id_cliente", 0),
            dic.get("id_entregador", 0),
            dic.get("situacao", "Pedido realizado")
        )