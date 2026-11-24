from Model.Comercio.cliente import Cliente
from Model.Comercio.categoria import Categoria
from Model.Comercio.produto import Produto
from Model.DAO.clienteDAO import ClienteDAO
from Model.DAO.categoriaDAO import CategoriaDAO
from Model.DAO.produtoDAO import ProdutoDAO

class Service:
    @staticmethod
    def Cliente_Inserir(nome, email, fone,senha):
        c = Cliente(0, nome, email, fone,senha)
        ClienteDAO.Inserir(c)

    @staticmethod
    def Cliente_Listar():
        return ClienteDAO.Listar()

    @staticmethod
    def Cliente_Listar_id(id):
        return ClienteDAO.Listar_id(id)

    @staticmethod
    def Cliente_Atualizar(id,nome,email,fone,senha):
        c = Cliente(id, nome, email, fone,senha)
        ClienteDAO.Atualizar(c)

    @staticmethod
    def Cliente_Excluir(id):
        c = ClienteDAO.Listar_id(id)
        if c is not None:
            ClienteDAO.Excluir(c)

    @staticmethod
    def Categoria_Inserir(descricao):
        c = Categoria(0, descricao)
        CategoriaDAO.Inserir(c)

    @staticmethod
    def Categoria_Listar():
        return CategoriaDAO.Listar()

    @staticmethod
    def Categoria_Listar_id(id):
        return CategoriaDAO.Listar_id(id)

    @staticmethod
    def Categoria_Atualizar(id, descricao):
        c = Categoria(id, descricao)
        CategoriaDAO.Atualizar(c)

    @staticmethod
    def Categoria_Excluir(id):
        c = CategoriaDAO.Listar_id(id)
        if c is not None:
            CategoriaDAO.Excluir(c)

    @staticmethod
    def Produto_Inserir(descricao, preco, estoque, idCategoria):
        p = Produto(0, descricao, preco, estoque, idCategoria)
        ProdutoDAO.Inserir(p)

    @staticmethod
    def Produto_Listar():
        return ProdutoDAO.Listar()

    @staticmethod
    def Produto_Listar_id(id):
        return ProdutoDAO.Listar_id(id)

    @staticmethod
    def Produto_Atualizar(id,descricao,preco,estoque,idCategoria):
        p = Produto(id, descricao, preco, estoque, idCategoria)
        ProdutoDAO.Atualizar(p)

    @staticmethod
    def Produto_Excluir(id):
        p = ProdutoDAO.Listar_id(id)
        if p is not None:
            ProdutoDAO.Excluir(p)

    @staticmethod
    def Produto_Reajustar(percentual):
        for p in ProdutoDAO.Listar():
            novo_preco = p.getPreco() * (1 + percentual / 100)
            p.setPreco(novo_preco)
            ProdutoDAO.Atualizar(p)

    @staticmethod
    def Cliente_criar_Admin():
        for c in Service.Cliente_Listar():
            if c.getEmail()=="admin": return
        Service.Cliente_Inserir("admin", "admin","fone","1234")   

    @staticmethod
    def Cliente_Autenticar(email,senha):
        for c in Service.Cliente_Listar():
            if c.getEmail()==email and c.getSenha()==senha:
                return {"id": c.getId(), "nome": c.getNome()}
        return None     