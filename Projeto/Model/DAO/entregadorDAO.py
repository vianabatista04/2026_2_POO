import json
from Model.Comercio.entregador import Entregador
from Model.DAO.dao import DAO

class EntregadorDAO(DAO):
    _arquivo="entregadores.json"
    _objetos=[]

    @classmethod
    def Abrir(cls):
        cls._objetos=[]
        try:
            with open(cls._arquivo, mode="r", encoding="utf-8") as arquivo:
                entregadores_json=json.load(arquivo)
                for obj in entregadores_json:
                    e=Entregador.from_json(obj)
                    cls._objetos.append(e)
        except FileNotFoundError:
            pass