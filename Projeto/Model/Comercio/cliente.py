class Cliente:
    def __init__(self,id,nome,email,fone,senha):
        self.setId(id)
        self.setNome(nome)
        self.setEmail(email)
        self.setFone(fone)
        self.setSenha(senha)
        
    def setId(self,id):
        if id is None or id<0:
            raise ValueError("O ID precisa ser um número maior que 0!")
        self.__id=id
    def getId(self):
        return self.__id
    
    def setNome(self,nome):
        if not nome or nome.strip()=="":
            raise ValueError("O nome não pode ser vazio!")
        self.__nome=nome
    def getNome(self):
        return self.__nome

    def setEmail(self,email):
        if not email or email.strip()=="":
            raise ValueError("O email não pode ser vazio!")
        self.__email=email
    def getEmail(self):
        return self.__email
    
    def setFone(self, fone):
        if not fone or len(fone.strip()) != 11: 
            raise ValueError("Telefone precisa ser informado e com DDD e dígito nove na frente")
        self.__fone=fone
    def getFone(self):
        return self.__fone    
    
    def setSenha(self,senha):
        if senha is None or senha.strip()=="":
            raise ValueError("A senha não pode ser vazia!")
        self.__senha=senha
    def getSenha(self):
        return self.__senha    
    
    def __str__(self):
        return f"ID: {self.getId()} | Nome: {self.getNome()} | Email: {self.getEmail()} | Fone: {self.getFone()} "
    
    def to_json(self):
        return {
            "id": self.__id,
            "nome": self.__nome,
            "email": self.__email,
            "fone": self.__fone,
            "senha": self.__senha
        }

    @staticmethod
    def from_json(dic):
        return Cliente(dic["id"],dic["nome"], dic["email"],dic["fone"], dic["senha"])