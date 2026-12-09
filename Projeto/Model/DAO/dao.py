from abc import ABC, abstractmethod
import json

class DAO(ABC):
    _arquivo=""
    _objetos=[]

    @classmethod
    def Inserir(cls,obj):
        cls.Abrir()
        id=0
        for aux in cls._objetos:
            if aux.getId()>id:
                id=aux.getId()
        obj.setId(id+1)
        cls._objetos.append(obj)
        cls.Salvar()

    @classmethod
    def Listar(cls):
        cls.Abrir()
        return cls._objetos.copy()

    @classmethod
    def Listar_id(cls, id):
        cls.Abrir()
        for objeto in cls._objetos:
            if objeto.getId()==id:
                return objeto
        return None

    @classmethod
    def Atualizar(cls,obj):
        obj_existe=cls.Listar_id(obj.getId())
        if obj_existe:
            cls._objetos.remove(obj_existe)
            cls._objetos.append(obj)
            cls.Salvar()

    @classmethod
    def Excluir(cls,obj):
        obj_existe=cls.Listar_id(obj.getId())
        if obj_existe:
            cls._objetos.remove(obj_existe)
            cls.Salvar()

    @classmethod
    def Salvar(cls):
        with open(cls._arquivo, mode="w", encoding="utf-8") as arquivo:
            dados=[obj.to_json() for obj in cls._objetos]
            json.dump(dados, arquivo, indent=4, ensure_ascii=False)

    @classmethod
    @abstractmethod
    def Abrir(cls):
        pass