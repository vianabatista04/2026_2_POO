
import json
from Model.Comercio.cliente import Cliente
from Model.DAO.dao import DAO


class ClienteDAO(DAO):
    _arquivo = "clientes.json"
    _objetos = []

    @classmethod
    def Abrir(cls):
        cls._objetos = []

        try:
            with open(cls._arquivo, mode="r", encoding="utf-8") as arquivo:
                dados = json.load(arquivo)

                for obj in dados:
                    cls._objetos.append(Cliente.from_json(obj))

        except (FileNotFoundError, json.JSONDecodeError):
            pass
