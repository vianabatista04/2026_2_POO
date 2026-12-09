
import json
from Model.Comercio.categoria import Categoria
from Model.DAO.dao import DAO


class CategoriaDAO(DAO):
    _arquivo = "categoria.json"
    _objetos = []

    @classmethod
    def Abrir(cls):
        cls._objetos = []

        try:
            with open(cls._arquivo, mode="r", encoding="utf-8") as arquivo:
                dados = json.load(arquivo)

                for obj in dados:
                    cls._objetos.append(Categoria.from_json(obj))

        except (FileNotFoundError, json.JSONDecodeError):
            pass