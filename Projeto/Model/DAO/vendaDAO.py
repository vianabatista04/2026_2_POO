import json
from Model.Comercio.venda import Venda
from Model.DAO.dao import DAO

class VendaDAO(DAO):
    _arquivo= "vendas.json"
    _objetos=[]
    
    @classmethod
    def Abrir(cls):
        cls._objetos=[]
        try:
            with open(cls._arquivo, mode="r", encoding="utf-8")as arquivo:
                vendas_json=json.load(arquivo)
                for obj in vendas_json:
                    c=Venda.from_json(obj)
                    cls._objetos.append(c)
        except FileNotFoundError:
            pass
