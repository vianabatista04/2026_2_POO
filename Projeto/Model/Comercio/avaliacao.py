
class Avaliacao:
    def __init__(self, id, nota, comentario, id_cliente, id_produto):
        self.setId(id)
        self.setNota(nota)
        self.setComentario(comentario)
        self.setId_C(id_cliente)
        self.setId_P(id_produto)

    def getId(self):
        return self.__id

    def setId(self, id):
        if id is None or id < 0:
            raise ValueError("O ID precisa ser maior ou igual a 0!")
        self.__id = id

    def getNota(self):
        return self.__nota

    def setNota(self, nota):
        if nota is None or nota < 1 or nota > 5:
            raise ValueError("A nota deve ser entre 1 e 5!")
        self.__nota = int(nota)

    def getComentario(self):
        return self.__comentario

    def setComentario(self, comentario):
        self.__comentario = comentario.strip() if comentario else ""

    def getId_C(self):
        return self.__id_c

    def setId_C(self, id_c):
        if id_c is None or id_c <= 0:
            raise ValueError("O ID do cliente precisa ser válido!")
        self.__id_c = id_c

    def getId_P(self):
        return self.__id_p

    def setId_P(self, id_p):
        if id_p is None or id_p <= 0:
            raise ValueError("O ID do produto precisa ser válido!")
        self.__id_p = id_p

    def to_json(self):
        return {
            "id": self.__id,
            "nota": self.__nota,
            "comentario": self.__comentario,
            "id_cliente": self.__id_c,
            "id_produto": self.__id_p
        }

    @staticmethod
    def from_json(dic):
        return Avaliacao(
            dic["id"],
            dic["nota"],
            dic["comentario"],
            dic["id_cliente"],
            dic["id_produto"]
        )
