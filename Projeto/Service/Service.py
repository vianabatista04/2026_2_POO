from Model.Comercio.cliente import Cliente
from Model.Comercio.categoria import Categoria
from Model.Comercio.produto import Produto
from Model.Comercio.venda import Venda
from Model.Comercio.vendaitem import VendaItem
from Model.DAO.clienteDAO import ClienteDAO
from Model.DAO.categoriaDAO import CategoriaDAO
from Model.DAO.produtoDAO import ProdutoDAO
from Model.DAO.vendaDAO import VendaDAO
from Model.DAO.vendaitemDAO import VendaItemDAO
from datetime import datetime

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
    def Cliente_criar_Admin():
        for c in Service.Cliente_Listar():
            if c.getEmail()=="admin": return
        Service.Cliente_Inserir("Administrador", "admin","84999999999","1234")   

    @staticmethod
    def Cliente_Autenticar(email,senha):
        for c in Service.Cliente_Listar():
            if c.getEmail()==email and c.getSenha()==senha:
                return {"id": c.getId(), "nome": c.getNome(), "email": c.getEmail()}
        return None     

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
    def Venda_carrinho_cliente(id_cliente):
        for v in VendaDAO.Listar():
            if v.getId_C()==id_cliente and v.getC()==True:
                return v
        novo_carrinho=Venda(0,None,True,0.0,id_cliente)
        VendaDAO.Inserir(novo_carrinho)
        for v in VendaDAO.Listar():
            if v.getId_C()==id_cliente and v.getC()==True:
                return v

    @staticmethod
    def Venda_inserir_item(id_cliente,id_produto,qtd):
        produto=Service.Produto_Listar_id(id_produto)
        if not produto or produto.getEstq()<qtd:
            raise ValueError("Produto Indisponível ou estoque insulficiente!")
        carrinho=Service.Venda_carrinho_cliente(id_cliente)
        item_exist=None
        for vi in VendaItemDAO.Listar():
            if vi.getId_V()==carrinho.getId() and vi.getId_P()==id_produto:
                item_exist=vi
                break
        if item_exist:
            nova_qtd=item_exist.getQtd()+qtd
            if produto.getEstq()<nova_qtd:
                raise ValueError("Estoque insulficiente para a quantidade total!")
            item_exist.setQtd(nova_qtd)
            VendaItemDAO.Atualizar(item_exist)
        else:
            novo_item=VendaItem(0,qtd,produto.getPreco(),carrinho.getId(),id_produto)
            VendaItemDAO.Inserir(novo_item)
        total=0.0
        for vi in VendaItemDAO.Listar():
            if vi.getId_V()==carrinho.getId():
                total+=vi.getQtd()*vi.getPreco()
        carrinho.setT(total)
        VendaDAO.Atualizar(carrinho)

    @staticmethod
    def Venda_visualizar_carrinho(id_cliente):
        carrinho = Service.Venda_carrinho_cliente(id_cliente)
        itens = []
        total=0.0
        for vi in VendaItemDAO.Listar():
            if vi.getId_V() == carrinho.getId():
                prod = Service.Produto_Listar_id(vi.getId_P())
                subtotal=vi.getQtd()*vi.getPreco()
                total+=subtotal
                itens.append({
                    "produto": prod.getDesc() if prod else "Produto removido",
                    "qtd": vi.getQtd(),
                    "preco": vi.getPreco(),
                    "subtotal": subtotal
                })
        if carrinho.getT()!=total:
            carrinho.setT(total)
            VendaDAO.Atualizar(carrinho)        
        return carrinho, itens

    @staticmethod
    def Venda_comprar_carrinho(id_cliente):
        carrinho = Service.Venda_carrinho_cliente(id_cliente)
        itens = [vi for vi in VendaItemDAO.Listar() if vi.getId_V() == carrinho.getId()]
        if not itens:
            raise ValueError("O carrinho está vazio!")
        for vi in itens:
            prod = Service.Produto_Listar_id(vi.getId_P())
            if prod.getEstq() < vi.getQtd():
                raise ValueError(f"Estoque insuficiente para {prod.getDesc()}")
            prod.setEstq(prod.getEstq() - vi.getQtd())
            Service.Produto_Atualizar(prod.getId(), prod.getDesc(), prod.getPreco(), prod.getEstq(), prod.getId_Cat())
        carrinho.setD(datetime.now())
        carrinho.setC(False)
        VendaDAO.Atualizar(carrinho)

    @staticmethod
    def Venda_listar_minhas_compras(id_cliente):
        return [v for v in VendaDAO.Listar() if v.getId_C()==id_cliente and v.getC()==False]
    
    @staticmethod
    def Venda_listar_todas():
        return [v for v in VendaDAO.Listar() if v.getC()==False]
