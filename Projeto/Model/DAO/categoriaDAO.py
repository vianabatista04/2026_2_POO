import json
from Model.Comercio.categoria import Categoria
from Model.DAO.dao import DAO

class CategoriaDAO(DAO):
    _arquivo= "categoria.json"
    _objetos=[]
    
    @classmethod
    def Abrir(cls):
        cls._objetos=[]
        try:
            with open(cls._arquivo, mode="r", encoding="utf-8")as arquivo:
                categoria_json=json.load(arquivo)
                for obj in categoria_json:
                    c=Categoria.from_json(obj)
                    cls._objetos.append(c)
        except FileNotFoundError:
            pass