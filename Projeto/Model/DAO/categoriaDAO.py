import json
from Model.Comercio.categoria import Categoria

class CategoriaDAO:
    _arquivo= "categoria.json"
    __objetos=[]
    
    @classmethod
    def Inserir(cls,obj):
        cls.Abrir()
        id=0
        for aux in cls.__objetos:
            if aux.getId()>id:
                id=aux.getId()
        obj.setId(id+1)
        cls.__objetos.append(obj)
        cls.Salvar()
    
    @classmethod
    def Listar(cls):
        cls.Abrir()
        return cls.__objetos
    
    @classmethod
    def Listar_id(cls,id):
        cls.Abrir()
        for objeto in cls.__objetos:
            if objeto.getId() == id:
                return objeto
        return None
    
    @classmethod
    def Atualizar(cls,obj):
        categoria_existente=cls.Listar_id(obj.getId())
        if categoria_existente:
            categoria_existente.setDesc(obj.getDesc())
            cls.Salvar()
    
    @classmethod
    def Excluir(cls,obj): 
        categoria_existente=cls.Listar_id(obj.getId())
        if categoria_existente:
            cls.__objetos.remove(categoria_existente)
            cls.Salvar()

    @classmethod
    def Abrir(cls):
        cls.__objetos=[]
        try:
            with open(cls._arquivo, mode="r", encoding="utf-8")as arquivo:
                categoria_json=json.load(arquivo)
                for obj in categoria_json:
                    c=Categoria.from_json(obj)
                    cls.__objetos.append(c)
        except FileNotFoundError:
            pass

    @classmethod
    def Salvar(cls):
        with open(cls._arquivo, mode="w", encoding="utf-8") as arquivo:
            dados=[categoria.to_json() for categoria in cls.__objetos]
            json.dump(dados, arquivo, indent=4, ensure_ascii=False)
