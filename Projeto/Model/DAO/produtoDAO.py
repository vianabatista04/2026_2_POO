import json
from Model.Comercio.produto import Produto
from Model.DAO.dao import DAO

class ProdutoDAO(DAO):
    _arquivo= "produto.json"
    _objetos=[]
    
    @classmethod
    def Abrir(cls):
        cls._objetos=[]
        try:
            with open(cls._arquivo, mode="r", encoding="utf-8")as arquivo:
                produto_json=json.load(arquivo)
                for obj in produto_json:
                    c=Produto.from_json(obj)
                    cls._objetos.append(c)
        except FileNotFoundError:
            pass
