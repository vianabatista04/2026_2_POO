
import datetime

from Model.Comercio.cliente import Cliente
from Model.Comercio.entregador import Entregador
from Model.Comercio.categoria import Categoria
from Model.Comercio.produto import Produto
from Model.Comercio.venda import Venda
from Model.Comercio.vendaitem import VendaItem
from Model.Comercio.avaliacao import Avaliacao

from Model.DAO.clienteDAO import ClienteDAO
from Model.DAO.entregadorDAO import EntregadorDAO
from Model.DAO.categoriaDAO import CategoriaDAO
from Model.DAO.produtoDAO import ProdutoDAO
from Model.DAO.vendaDAO import VendaDAO
from Model.DAO.vendaitemDAO import VendaItemDAO
from Model.DAO.avaliacaoDAO import AvaliacaoDAO


class Service:

    # ==================================================
    # VALIDAÇÕES GERAIS
    # ==================================================

    @staticmethod
    def _verificar_email_existente(
        email,
        ignorar_cliente_id=None,
        ignorar_entregador_id=None
    ):
        email_min = email.strip().lower()

        for c in ClienteDAO.Listar():
            if (
                c.getEmail().strip().lower() == email_min
                and c.getId() != ignorar_cliente_id
            ):
                raise ValueError(
                    "Já existe um usuário cadastrado com este e-mail!"
                )

        for e in EntregadorDAO.Listar():
            if (
                e.getEmail().strip().lower() == email_min
                and e.getId() != ignorar_entregador_id
            ):
                raise ValueError(
                    "Já existe um usuário cadastrado com este e-mail!"
                )

    # ==================================================
    # CLIENTE
    # ==================================================

    @staticmethod
    def Cliente_Inserir(nome, email, fone, senha):
        cliente = Cliente(0, nome, email, fone, senha)

        Service._verificar_email_existente(cliente.getEmail())

        ClienteDAO.Inserir(cliente)

    @staticmethod
    def Cliente_Listar():
        return ClienteDAO.Listar()

    @staticmethod
    def Cliente_Listar_id(id):
        return ClienteDAO.Listar_id(id)

    @staticmethod
    def Cliente_Atualizar(id, nome, email, fone, senha):
        cliente_atual = ClienteDAO.Listar_id(id)

        if cliente_atual is None:
            raise ValueError("Cliente não encontrado!")

        if (
            cliente_atual.getEmail().strip().lower() == "admin"
            and email.strip().lower() != "admin"
        ):
            raise ValueError(
                "O e-mail do administrador não pode ser alterado!"
            )

        cliente = Cliente(id, nome, email, fone, senha)

        Service._verificar_email_existente(
            cliente.getEmail(),
            ignorar_cliente_id=id
        )

        ClienteDAO.Atualizar(cliente)

    @staticmethod
    def Cliente_Excluir(id):
        cliente = ClienteDAO.Listar_id(id)

        if cliente is None:
            raise ValueError("Cliente não encontrado!")

        if cliente.getEmail().strip().lower() == "admin":
            raise ValueError(
                "Não é possível excluir o usuário administrador!"
            )

        for venda in VendaDAO.Listar():
            if venda.getId_C() == id:
                raise ValueError(
                    "Não é possível excluir cliente pois possui "
                    "vendas ou carrinho vinculado!"
                )

        ClienteDAO.Excluir(cliente)

    # ==================================================
    # ENTREGADOR
    # ==================================================

    @staticmethod
    def Entregador_Inserir(nome, email, fone, senha):
        entregador = Entregador(0, nome, email, fone, senha)

        Service._verificar_email_existente(
            entregador.getEmail()
        )

        EntregadorDAO.Inserir(entregador)

    @staticmethod
    def Entregador_Listar():
        return EntregadorDAO.Listar()

    @staticmethod
    def Entregador_Listar_id(id):
        return EntregadorDAO.Listar_id(id)

    @staticmethod
    def Entregador_Atualizar(id, nome, email, fone, senha):
        entregador_atual = EntregadorDAO.Listar_id(id)

        if entregador_atual is None:
            raise ValueError("Entregador não encontrado!")

        entregador = Entregador(
            id, nome, email, fone, senha
        )

        Service._verificar_email_existente(
            entregador.getEmail(),
            ignorar_entregador_id=id
        )

        EntregadorDAO.Atualizar(entregador)

    @staticmethod
    def Entregador_Excluir(id):
        entregador = EntregadorDAO.Listar_id(id)

        if entregador is None:
            raise ValueError("Entregador não encontrado!")

        for venda in VendaDAO.Listar():
            if venda.getId_E() == id:
                raise ValueError(
                    "Não é possível excluir entregador pois "
                    "possui entregas vinculadas!"
                )

        EntregadorDAO.Excluir(entregador)

    # ==================================================
    # CATEGORIA
    # ==================================================

    @staticmethod
    def Categoria_Inserir(descricao):
        categoria = Categoria(0, descricao)

        descricao_min = categoria.getDesc().strip().lower()

        for c in CategoriaDAO.Listar():
            if c.getDesc().strip().lower() == descricao_min:
                raise ValueError(
                    "Já existe uma categoria com essa descrição cadastrada!"
                )

        CategoriaDAO.Inserir(categoria)

    @staticmethod
    def Categoria_Listar():
        return CategoriaDAO.Listar()

    @staticmethod
    def Categoria_Listar_id(id):
        return CategoriaDAO.Listar_id(id)

    @staticmethod
    def Categoria_Atualizar(id, descricao):
        categoria_atual = CategoriaDAO.Listar_id(id)

        if categoria_atual is None:
            raise ValueError("Categoria não encontrada!")

        categoria = Categoria(id, descricao)

        descricao_min = categoria.getDesc().strip().lower()

        for c in CategoriaDAO.Listar():
            if (
                c.getDesc().strip().lower() == descricao_min
                and c.getId() != id
            ):
                raise ValueError(
                    "Já existe uma categoria com essa descrição cadastrada!"
                )

        CategoriaDAO.Atualizar(categoria)

    @staticmethod
    def Categoria_Excluir(id):
        categoria = CategoriaDAO.Listar_id(id)

        if categoria is None:
            raise ValueError("Categoria não encontrada!")

        for produto in ProdutoDAO.Listar():
            if produto.getId_Cat() == id:
                raise ValueError(
                    "Não é possível excluir categoria pois "
                    "possui produto vinculado!"
                )

        CategoriaDAO.Excluir(categoria)

    # ==================================================
    # PRODUTO
    # ==================================================

    @staticmethod
    def Produto_Inserir(
        descricao,
        preco,
        estoque,
        idCategoria,
        imagem=""
    ):
        categoria = CategoriaDAO.Listar_id(idCategoria)

        if categoria is None:
            raise ValueError("Categoria não encontrada!")

        produto = Produto(
            0,
            descricao,
            preco,
            estoque,
            idCategoria,
            imagem or ""
        )

        descricao_min = produto.getDesc().strip().lower()

        for p in ProdutoDAO.Listar():
            if p.getDesc().strip().lower() == descricao_min:
                raise ValueError(
                    "Já existe um produto cadastrado com esta descrição!"
                )

        ProdutoDAO.Inserir(produto)

    @staticmethod
    def Produto_Listar():
        return ProdutoDAO.Listar()

    @staticmethod
    def Produto_Listar_id(id):
        return ProdutoDAO.Listar_id(id)

    @staticmethod
    def Produto_Atualizar(
        id,
        descricao,
        preco,
        estoque,
        idCategoria,
        imagem=None
    ):
        produto_atual = ProdutoDAO.Listar_id(id)

        if produto_atual is None:
            raise ValueError("Produto não encontrado!")

        categoria = CategoriaDAO.Listar_id(idCategoria)

        if categoria is None:
            raise ValueError("Categoria não encontrada!")

        imagem_final = (
            imagem
            if imagem is not None
            else produto_atual.getImagem()
        )

        produto = Produto(
            id,
            descricao,
            preco,
            estoque,
            idCategoria,
            imagem_final
        )

        descricao_min = produto.getDesc().strip().lower()

        for p in ProdutoDAO.Listar():
            if (
                p.getDesc().strip().lower() == descricao_min
                and p.getId() != id
            ):
                raise ValueError(
                    "Já existe um produto cadastrado com esta descrição!"
                )

        ProdutoDAO.Atualizar(produto)

    @staticmethod
    def Produto_Excluir(id):
        produto = ProdutoDAO.Listar_id(id)

        if produto is None:
            raise ValueError("Produto não encontrado!")

        for item in VendaItemDAO.Listar():
            if item.getId_P() == id:
                raise ValueError(
                    "Não é possível excluir produto pois está "
                    "vinculado a uma venda ou carrinho!"
                )

        ProdutoDAO.Excluir(produto)

    @staticmethod
    def Produto_Reajustar(percentual):
        if (
            percentual is None
            or not isinstance(percentual, (int, float))
            or isinstance(percentual, bool)
            or percentual == 0
            or percentual <= -100
        ):
            raise ValueError(
                "Informe um percentual válido, diferente de zero "
                "e maior que -100!"
            )

        produtos = ProdutoDAO.Listar()

        for produto in produtos:
            novo_preco = produto.getPreco() * (
                1 + percentual / 100
            )

            produto.setPreco(round(novo_preco, 2))

            ProdutoDAO.Atualizar(produto)

    # ==================================================
    # AUTENTICAÇÃO
    # ==================================================

    @staticmethod
    def Cliente_criar_Admin():
        for cliente in ClienteDAO.Listar():
            if cliente.getEmail().strip().lower() == "admin":
                return

        Service.Cliente_Inserir(
            "admin",
            "admin",
            "99999999999",
            "1234"
        )

    @staticmethod
    def Cliente_Autenticar(email, senha):
        if not email or not senha:
            return None

        email = email.strip().lower()

        for cliente in ClienteDAO.Listar():
            if (
                cliente.getEmail().strip().lower() == email
                and cliente.getSenha() == senha
            ):
                tipo = (
                    "admin"
                    if email == "admin"
                    else "cliente"
                )

                return {
                    "id": cliente.getId(),
                    "nome": cliente.getNome(),
                    "tipo": tipo
                }

        for entregador in EntregadorDAO.Listar():
            if (
                entregador.getEmail().strip().lower() == email
                and entregador.getSenha() == senha
            ):
                return {
                    "id": entregador.getId(),
                    "nome": entregador.getNome(),
                    "tipo": "entregador"
                }

        return None

    # ==================================================
    # CARRINHO
    # ==================================================

    @staticmethod
    def Carrinho_Inserir(id_cliente, id_produto, qtd):

        # Validar quantidade
        if (
            not isinstance(qtd, int)
            or isinstance(qtd, bool)
            or qtd <= 0
        ):
            raise ValueError(
                "A quantidade precisa ser um número inteiro maior que zero!"
            )

        # Verificar cliente
        cliente = ClienteDAO.Listar_id(id_cliente)

        if cliente is None:
            raise ValueError("Cliente não encontrado!")

        # Verificar produto
        produto = ProdutoDAO.Listar_id(id_produto)

        if produto is None:
            raise ValueError("Produto não encontrado!")

        # Procurar carrinho aberto
        carrinho = None

        for venda in VendaDAO.Listar():
            if (
                venda.getC()
                and venda.getId_C() == id_cliente
            ):
                carrinho = venda
                break

        # Procurar item existente
        item_existente = None

        if carrinho is not None:
            for item in VendaItemDAO.Listar():
                if (
                    item.getId_V() == carrinho.getId()
                    and item.getId_P() == id_produto
                ):
                    item_existente = item
                    break

        # Calcular quantidade total
        qtd_total = qtd

        if item_existente is not None:
            qtd_total += item_existente.getQtd()

        # Validar estoque antes de criar carrinho
        if qtd_total > produto.getEstq():
            raise ValueError(
                "Quantidade solicitada maior que o estoque disponível!"
            )

        # Criar carrinho somente depois das validações
        if carrinho is None:
            data = datetime.datetime.now().strftime("%d/%m/%Y")

            carrinho = Venda(
                0,
                data,
                True,
                0.0,
                id_cliente
            )

            VendaDAO.Inserir(carrinho)

        # Atualizar ou inserir item
        if item_existente is not None:
            item_existente.setQtd(qtd_total)

            VendaItemDAO.Atualizar(item_existente)

        else:
            item = VendaItem(
                0,
                qtd,
                produto.getPreco(),
                carrinho.getId(),
                id_produto
            )

            VendaItemDAO.Inserir(item)

        # Recalcular total
        total = 0.0

        for item in VendaItemDAO.Listar():
            if item.getId_V() == carrinho.getId():
                total += item.getQtd() * item.getPreco()

        carrinho.setT(total)

        VendaDAO.Atualizar(carrinho)

    @staticmethod
    def Carrinho_Visualizar(id_cliente):
        carrinho = None

        for venda in VendaDAO.Listar():
            if (
                venda.getId_C() == id_cliente
                and venda.getC()
            ):
                carrinho = venda
                break

        if carrinho is None:
            return None, []

        itens = [
            item for item in VendaItemDAO.Listar()
            if item.getId_V() == carrinho.getId()
        ]

        return carrinho, itens

    # ==================================================
    # COMPRAS E VENDAS
    # ==================================================

    @staticmethod
    def Cliente_Listar_Compras(id_cliente):
        return [
            venda for venda in VendaDAO.Listar()
            if (
                venda.getId_C() == id_cliente
                and not venda.getC()
            )
        ]

    @staticmethod
    def Admin_Listar_Vendas():
        return [
            venda for venda in VendaDAO.Listar()
            if not venda.getC()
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

        if carrinho is None or not itens:
            raise ValueError("Seu carrinho está vazio!")

        produtos_para_atualizar = []
        total_final = 0.0

        # Primeiro validar todos os produtos
        for item in itens:
            produto = ProdutoDAO.Listar_id(item.getId_P())

            if produto is None:
                raise ValueError(
                    f"O produto de ID {item.getId_P()} "
                    "não está mais disponível."
                )

            if produto.getEstq() < item.getQtd():
                raise ValueError(
                    f"Estoque insuficiente para '{produto.getDesc()}'. "
                    f"Solicitado: {item.getQtd()}, "
                    f"Disponível: {produto.getEstq()}."
                )

            produtos_para_atualizar.append(
                (produto, item.getQtd())
            )

            total_final += item.getQtd() * item.getPreco()

        # Somente depois de validar todos, baixar estoque
        for produto, qtd_comprada in produtos_para_atualizar:
            produto.setEstq(
                produto.getEstq() - qtd_comprada
            )

            ProdutoDAO.Atualizar(produto)

        # Finalizar compra
        carrinho.setC(False)
        carrinho.setD(datetime.date.today())
        carrinho.setT(round(total_final, 2))
        carrinho.setSituacao("Pedido realizado")

        VendaDAO.Atualizar(carrinho)

    # ==================================================
    # DISTRIBUIÇÃO E ENTREGA
    # ==================================================

    @staticmethod
    def Venda_Distribuir_Entrega(id_venda, id_entregador):
        venda = VendaDAO.Listar_id(id_venda)

        if venda is None or venda.getC():
            raise ValueError("Pedido não encontrado!")

        if venda.getSituacao() == "Pedido entregue":
            raise ValueError(
                "Este pedido já foi entregue e não pode ser redistribuído!"
            )

        entregador = EntregadorDAO.Listar_id(id_entregador)

        if entregador is None:
            raise ValueError("Entregador não encontrado!")

        venda.setId_E(id_entregador)
        venda.setSituacao("Pedido enviado")

        VendaDAO.Atualizar(venda)

    @staticmethod
    def Entregador_Listar_Entregas(id_entregador):
        return [
            venda for venda in VendaDAO.Listar()
            if (
                not venda.getC()
                and venda.getId_E() == id_entregador
            )
        ]

    @staticmethod
    def Entregador_Confirmar_Entrega(id_venda, id_entregador):
        venda = VendaDAO.Listar_id(id_venda)

        if venda is None or venda.getC():
            raise ValueError("Pedido não encontrado!")

        if venda.getId_E() != id_entregador:
            raise ValueError(
                "Pedido não encontrado para este entregador!"
            )

        if venda.getSituacao() == "Pedido entregue":
            raise ValueError("Esta entrega já foi confirmada!")

        if venda.getSituacao() != "Pedido enviado":
            raise ValueError(
                "Este pedido ainda não foi enviado para entrega!"
            )

        venda.setSituacao("Pedido entregue")

        VendaDAO.Atualizar(venda)

    # ==================================================
    # AVALIAÇÕES
    # ==================================================

    @staticmethod
    def Avaliacao_Inserir(
        id_cliente,
        id_produto,
        nota,
        comentario
    ):
        cliente = ClienteDAO.Listar_id(id_cliente)

        if cliente is None:
            raise ValueError("Cliente não encontrado!")

        produto = ProdutoDAO.Listar_id(id_produto)

        if produto is None:
            raise ValueError("Produto não encontrado!")

        if (
            not isinstance(nota, int)
            or isinstance(nota, bool)
            or nota < 1
            or nota > 5
        ):
            raise ValueError("A nota deve ser um número inteiro entre 1 e 5!")

        comprou_entregue = False

        compras = Service.Cliente_Listar_Compras(id_cliente)

        for venda in compras:
            if venda.getSituacao() != "Pedido entregue":
                continue

            itens = Service.Venda_Listar_Itens(venda.getId())

            for item in itens:
                if item.getId_P() == id_produto:
                    comprou_entregue = True
                    break

            if comprou_entregue:
                break

        if not comprou_entregue:
            raise ValueError(
                "Você só pode avaliar produtos de pedidos já entregues!"
            )

        # Atualizar avaliação existente
        for avaliacao in AvaliacaoDAO.Listar():
            if (
                avaliacao.getId_C() == id_cliente
                and avaliacao.getId_P() == id_produto
            ):
                avaliacao.setNota(nota)
                avaliacao.setComentario(comentario)

                AvaliacaoDAO.Atualizar(avaliacao)
                return

        # Criar nova avaliação
        nova = Avaliacao(
            0,
            nota,
            comentario,
            id_cliente,
            id_produto
        )

        AvaliacaoDAO.Inserir(nova)

    @staticmethod
    def Avaliacao_Listar_Produto(id_produto):
        return [
            avaliacao for avaliacao in AvaliacaoDAO.Listar()
            if avaliacao.getId_P() == id_produto
        ]
