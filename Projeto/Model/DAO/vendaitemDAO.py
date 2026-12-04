import json
from Model.Comercio.vendaitem import VendaItem
from Model.DAO.dao import DAO

class VendaItemDAO(DAO):
    _arquivo= "vendaitens.json"
    _objetos=[]
    
    @classmethod
    def Abrir(cls):
        cls._objetos=[]
        try:
            with open(cls._arquivo, mode="r", encoding="utf-8")as arquivo:
                vendaitens_json=json.load(arquivo)
                for obj in vendaitens_json:
                    c=VendaItem.from_json(obj)
                    cls._objetos.append(c)
        except FileNotFoundError:
            pass
