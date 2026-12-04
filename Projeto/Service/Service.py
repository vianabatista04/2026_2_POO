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
import datetime

class Service:
    @staticmethod
    def Cliente_Inserir(nome, email, fone,senha):
        cliente = Cliente(0, nome, email, fone,senha)
        email_min=cliente.getEmail().strip().lower()
        for c in ClienteDAO.Listar():
            if c.getEmail().strip().lower() == email_min:
                raise ValueError("Já existe um cliente cadastrado com este e-mail!")
        ClienteDAO.Inserir(cliente)

    @staticmethod
    def Cliente_Listar():
        return ClienteDAO.Listar()

    @staticmethod
    def Cliente_Listar_id(id):
        return ClienteDAO.Listar_id(id)

    @staticmethod
    def Cliente_Atualizar(id,nome,email,fone,senha):
        cliente_atual=ClienteDAO.Listar_id(id)
        if cliente_atual is None:
            raise ValueError("Cliente não encontrado!")
        if cliente_atual.getEmail()=="admin" and email.strip().lower()!="admin":
            raise ValueError("O e-mail do administrador não pode ser alterado!")
        cliente = Cliente(id, nome, email, fone,senha)
        email_min=cliente.getEmail().strip().lower()
        for c in ClienteDAO.Listar():
            if c.getEmail().strip().lower()==email_min and c.getId()!=cliente.getId():
                raise ValueError("Não pode usar e-mail duplicado!")
        ClienteDAO.Atualizar(cliente)

    @staticmethod
    def Cliente_Excluir(id):
        c = ClienteDAO.Listar_id(id)
        if c is None:
            raise ValueError("Cliente não encontrado!")
        if c.getEmail()=="admin":
            raise ValueError("Não é possível excluir o usuário administrador!")
        for v in VendaDAO.Listar():
            if v.getId_C()==id:
                raise ValueError("Não é possível excluir cliente pois possui vendas ou carrinho vinculado!")
        ClienteDAO.Excluir(c)

    @staticmethod
    def Categoria_Inserir(descricao):
        categoria = Categoria(0, descricao)
        cat_min=categoria.getDesc().strip().lower()
        for c in CategoriaDAO.Listar():
            if c.getDesc().strip().lower()==cat_min:
                raise ValueError("Já existe uma categoria com essa descrição cadastrada")
        CategoriaDAO.Inserir(categoria)

    @staticmethod
    def Categoria_Listar():
        return CategoriaDAO.Listar()

    @staticmethod
    def Categoria_Listar_id(id):
        return CategoriaDAO.Listar_id(id)

    @staticmethod
    def Categoria_Atualizar(id, descricao):
        categoria = Categoria(id, descricao)
        cat_min=categoria.getDesc().strip().lower()
        for cat in CategoriaDAO.Listar():
            if cat.getDesc().strip().lower()==cat_min and cat.getId()!=id:
                raise ValueError("Já existe uma categoria com essa descrição cadastrada")
        CategoriaDAO.Atualizar(categoria)

    @staticmethod
    def Categoria_Excluir(id):
        cat = CategoriaDAO.Listar_id(id)
        if cat is  None:
            raise ValueError("Categoria não encontrada!")
        for p in ProdutoDAO.Listar():
            if p.getId_Cat()==id:
                raise ValueError("Não é possível exluir categoria pois possui produto vinculado!")
        CategoriaDAO.Excluir(cat)

    @staticmethod
    def Produto_Inserir(descricao, preco, estoque, idCategoria):
        produto = Produto(0, descricao, preco, estoque, idCategoria)
        desc_min=produto.getDesc().strip().lower()
        for p in ProdutoDAO.Listar():
            if p.getDesc().strip().lower() == desc_min:
                raise ValueError("Já existe um produto cadastrado com esta descrição!")
        ProdutoDAO.Inserir(produto)

    @staticmethod
    def Produto_Listar():
        return ProdutoDAO.Listar()

    @staticmethod
    def Produto_Listar_id(id):
        return ProdutoDAO.Listar_id(id)

    @staticmethod
    def Produto_Atualizar(id,descricao,preco,estoque,idCategoria):
        produto = Produto(id, descricao, preco, estoque, idCategoria)
        desc_min=produto.getDesc().strip().lower()
        for p in ProdutoDAO.Listar():
            if p.getDesc().strip().lower() == desc_min and p.getId()!=id:
                raise ValueError("Já existe um produto cadastrado com esta descrição!")
        ProdutoDAO.Atualizar(produto)

    @staticmethod
    def Produto_Excluir(id):
        p = ProdutoDAO.Listar_id(id)
        if p is  None:
            raise ValueError("Produto não encontrado!")
        for vi in VendaItemDAO.Listar():
            if vi.getId_P()==id:
                raise ValueError("Não é possível exluir produto pois vinculado a um carrinho!")
        ProdutoDAO.Excluir(p)

    @staticmethod
    def Produto_Reajustar(percentual):
        if percentual is None or percentual ==0 or percentual <=-100:
            raise ValueError("Esse percentual não é possível adicionar no produto!")
        for p in ProdutoDAO.Listar():
            novo_preco = p.getPreco() * (1 + percentual / 100)
            p.setPreco(novo_preco)
            ProdutoDAO.Atualizar(p)

    @staticmethod
    def Cliente_criar_Admin():
        for c in Service.Cliente_Listar():
            if c.getEmail()=="admin": return
        Service.Cliente_Inserir("admin", "admin","99999999999","1234")   

    @staticmethod
    def Cliente_Autenticar(email,senha):
        for c in Service.Cliente_Listar():
            if c.getEmail()==email and c.getSenha()==senha:
                return {"id": c.getId(), "nome": c.getNome()}
        return None     
    
    @staticmethod
    def Carrinho_Inserir(id_cliente, id_produto, qtd):
        if qtd is None or qtd<=0:
            raise ValueError("A quantidade deve ser maior que zero! ")
        cliente = ClienteDAO.Listar_id(id_cliente)
        if cliente is None:
            raise ValueError("Cliente não encontrado! ")
        produto = ProdutoDAO.Listar_id(id_produto)
        if produto is None:
            raise ValueError("Produto não encontrado! ")
        carrinho = None
        for v in VendaDAO.Listar():
            if v.getId_C() == id_cliente and v.getC() is True:
                carrinho = v
                break
        if carrinho is None:
            nova_venda = Venda(0, datetime.date.today(), True, 0.0, id_cliente)
            VendaDAO.Inserir(nova_venda)
            for v in VendaDAO.Listar():
                if v.getId_C() == id_cliente and v.getC() is True:
                    carrinho = v
                    break    
        item_existente = None
        qtd_no_carrinho = 0
        for item in VendaItemDAO.Listar():
            if item.getId_V() == carrinho.getId() and item.getId_P() == id_produto:
                item_existente = item
                qtd_no_carrinho = item.getQtd()
                break
        qtd_total = qtd_no_carrinho + qtd
        if qtd_total > produto.getEstq():
            raise ValueError(
                f"Estoque insuficiente! Disponível: {produto.getEstq()} "
                f"(você já possui {qtd_no_carrinho} no carrinho)."
            )
        if item_existente is not None:
            item_existente.setQtd(qtd_total)
            item_existente.setPreco(produto.getPreco())
            VendaItemDAO.Atualizar(item_existente)
        else:
            novo_item = VendaItem(0, qtd, produto.getPreco(), carrinho.getId(), id_produto)
            VendaItemDAO.Inserir(novo_item)
        total_venda = 0.0
        for item in VendaItemDAO.Listar():
            if item.getId_V() == carrinho.getId():
                total_venda += item.getQtd() * item.getPreco()
        carrinho.setT(total_venda)
        VendaDAO.Atualizar(carrinho)        


    @staticmethod
    def Carrinho_Visualizar(id_cliente):
        carrinho = None
        for v in VendaDAO.Listar():
            if v.getId_C() == id_cliente and v.getC() is True:
                carrinho = v
                break
        if carrinho is None:
            return None, []
        itens = [
            item for item in VendaItemDAO.Listar()
            if item.getId_V() == carrinho.getId()
        ]
        return carrinho, itens
    
    @staticmethod
    def Cliente_Listar_Compras(id_cliente):
        return [
            v for v in VendaDAO.Listar()
            if v.getId_C() == id_cliente and v.getC() is False
        ]

    @staticmethod
    def Admin_Listar_Vendas():
        return [
            v for v in VendaDAO.Listar()
            if v.getC() is False
        ]

    @staticmethod
    def Venda_Listar_Itens(id_venda):
        return [
            item for item in VendaItemDAO.Listar()
            if item.getId_V() == id_venda
        ]

    @staticmethod
    def Carrinho_Comprar(id_cliente):
        carrinho, itens = Service.Carrinho_Visualizar(id_cliente)
        if carrinho is None or len(itens) == 0:
            raise ValueError("Seu carrinho está vazio!")
        produtos_para_atualizar = []
        total_final = 0.0
        for item in itens:
            produto = ProdutoDAO.Listar_id(item.getId_P())
            if produto is None:
                raise ValueError(f"Um dos produtos do carrinho (ID {item.getId_P()}) não está mais disponível.")
            if produto.getEstq() < item.getQtd():
                raise ValueError(
                    f"Estoque insuficiente para '{produto.getDesc()}'. "
                    f"Solicitado: {item.getQtd()}, Disponível: {produto.getEstq()}."
                )
            produtos_para_atualizar.append((produto, item.getQtd()))
            total_final += item.getQtd() * item.getPreco()
        for produto, qtd_comprada in produtos_para_atualizar:
            novo_estoque = produto.getEstq() - qtd_comprada
            produto.setEstq(novo_estoque)
            ProdutoDAO.Atualizar(produto)
        carrinho.setC(False)
        carrinho.setD(datetime.date.today())
        carrinho.setT(total_final)
        VendaDAO.Atualizar(carrinho)