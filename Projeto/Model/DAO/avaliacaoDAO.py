
import json
from Model.Comercio.avaliacao import Avaliacao
from Model.DAO.dao import DAO


class AvaliacaoDAO(DAO):
    _arquivo = "avaliacoes.json"
    _objetos = []

    @classmethod
    def Abrir(cls):
        cls._objetos = []

        try:
            with open(cls._arquivo, mode="r", encoding="utf-8") as arquivo:
                dados = json.load(arquivo)

                for obj in dados:
                    cls._objetos.append(Avaliacao.from_json(obj))

        except (FileNotFoundError, json.JSONDecodeError):
            pass
