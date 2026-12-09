from Template.manterclienteUI import ManterClienteUI
from Template.mantercategoriaUI import ManterCategoriaUI
from Template.manterprodutoUI import ManterProdutoUI
from Template.reajustarprodutoUI import ReajustarProdutoUI
from Template.abrircontaUI import AbrirContaUI
from Template.loginUI import LoginUI
from Template.perfilclienteUI import PerfilClienteUI
from Template.listarvendasUI import ListarVendasUI
from Template.minhascomprasUI import MinhasComprasUI
from Template.carrinhoUI import CarrinhoUI
from Template.listarprodutosUI import ListarProdutosUI
from Template.abrircontaEntregadorUI import AbrirContaEntregadorUI
from Template.perfilEntregadorUI import PerfilEntregadorUI
from Template.minhasEntregasUI import MinhasEntregasUI
from Template.manterEntregadorUI import ManterEntregadorUI
from Template.distribuirEntregasUI import DistribuirEntregasUI
from Template.avaliarprodutoUI import AvaliarProdutoUI  # NOVO

from Service.Service import Service
import streamlit as st


class IndexUI:

    @staticmethod
    def menu_admin():
        op = st.sidebar.selectbox(
            "Menu",
            [
                "Cadastro de Clientes",
                "Cadastro de Categorias",
                "Cadastro de Produtos",
                "Cadastro de Entregadores",
                "Reajustar Preços",
                "Listar Vendas",
                "Distribuir Entregas"
            ]
        )

        if op == "Cadastro de Clientes":
            ManterClienteUI.main()

        elif op == "Cadastro de Categorias":
            ManterCategoriaUI.main()

        elif op == "Cadastro de Produtos":
            ManterProdutoUI.main()

        elif op == "Cadastro de Entregadores":
            ManterEntregadorUI.main()

        elif op == "Reajustar Preços":
            ReajustarProdutoUI.main()

        elif op == "Listar Vendas":
            ListarVendasUI.main()

        elif op == "Distribuir Entregas":
            DistribuirEntregasUI.main()

    @staticmethod
    def menu_visitante():
        op = st.sidebar.selectbox(
            "Menu",
            [
                "Entrar no Sistema",
                "Abrir Conta",
                "Abrir Conta de Entregador"
            ]
        )

        if op == "Entrar no Sistema":
            LoginUI.main()

        elif op == "Abrir Conta":
            AbrirContaUI.main()

        elif op == "Abrir Conta de Entregador":
            AbrirContaEntregadorUI.main()

    @staticmethod
    def menu_cliente():
        op = st.sidebar.selectbox(
            "Menu",
            [
                "Listar Produtos",
                "Carrinho",
                "Minhas Compras",
                "Avaliar Produtos",  
                "Meus Dados"
            ]
        )

        if op == "Listar Produtos":
            ListarProdutosUI.main()

        elif op == "Carrinho":
            CarrinhoUI.main()

        elif op == "Minhas Compras":
            MinhasComprasUI.main()

        elif op == "Avaliar Produtos":  
            AvaliarProdutoUI.main()

        elif op == "Meus Dados":
            PerfilClienteUI.main()

    @staticmethod
    def menu_entregador():
        op = st.sidebar.selectbox(
            "Menu",
            ["Minhas Entregas", "Meus Dados"]
        )

        if op == "Minhas Entregas":
            MinhasEntregasUI.main()

        elif op == "Meus Dados":
            PerfilEntregadorUI.main()

    @staticmethod
    def sair_do_sistema():
        if st.sidebar.button("Sair"):
            st.session_state.pop("usuario_id", None)
            st.session_state.pop("usuario_nome", None)
            st.session_state.pop("usuario_tipo", None)
            st.rerun()

    @staticmethod
    def sidebar():
        if ("usuario_id" not in st.session_state or "usuario_tipo" not in st.session_state):
            IndexUI.menu_visitante()
        else:
            st.sidebar.write(
                "Bem-vindo(a), " + st.session_state["usuario_nome"]
            )
            tipo = st.session_state.get("usuario_tipo")
            if tipo == "admin":
                IndexUI.menu_admin()
            elif tipo == "cliente":
                IndexUI.menu_cliente()
            elif tipo == "entregador":
                IndexUI.menu_entregador()
            else:
                st.error("Tipo de usuário inválido. Entre novamente no sistema.")
            IndexUI.sair_do_sistema()

    @staticmethod
    def main():
        Service.Cliente_criar_Admin()
        IndexUI.sidebar()

IndexUI.main()