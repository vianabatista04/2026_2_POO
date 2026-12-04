import json
from Model.Comercio.cliente import Cliente
from Model.DAO.dao import DAO

class ClienteDAO(DAO):
    _arquivo= "clientes.json"
    _objetos=[]
    
    @classmethod
    def Abrir(cls):
        cls._objetos=[]
        try:
            with open(cls._arquivo, mode="r", encoding="utf-8")as arquivo:
                clientes_json=json.load(arquivo)
                for obj in clientes_json:
                    c=Cliente.from_json(obj)
                    cls._objetos.append(c)
        except FileNotFoundError:
            pass
