from Template.manterclienteUI import ManterClienteUI
from Template.mantercategoriaUI import ManterCategoriaUI
from Template.manterprodutoUI import ManterProdutoUI
from Template.reajustarprodutoUI import ReajustarProdutoUI
from Template.abrircontaUI import AbrirContaUI
from Template.loginUI import LoginUI
from Template.perfilclienteUI import PerfilClienteUI
from Service import Service
import streamlit as st

class IndexUI:
    def menu_admin():
        op=st.sidebar.selectbox("Menu", ["Cadastro de Clientes", "Cadastro de Categorias", "Cadastro de Produtos", "Reajustar Preços"])
        if op == "Cadastro de Clientes": ManterClienteUI.main()
        if op == "Cadastro de Categorias": ManterCategoriaUI.main()
        if op == "Cadastro de Produtos": ManterProdutoUI.main()
        if op == "Reajustar Preços": ReajustarProdutoUI.main()

    def menu_visitante():
        op=st.sidebar.selectbox("Menu", ["Entrar no Sistema", "Abrir Conta"])
        if op=="Entrar no Sistema": LoginUI.main()
        if op=="Abrir Conta": AbrirContaUI.main()

    def menu_cliente():
        op=st.sidebar.selectbox("Menu", ["Meus Dados"])
        if op=="Meus Dados": PerfilClienteUI.main()

    def sair_do_sistema():
        if st.sidebar.button("Sair"):
            del st.session_state["usuario_id"]
            del st.session_state["usuario_nome"]
            st.rerun()

    def sidebar():
        if "usuario_id" not in st.session_state:
            IndexUI.menu_visitante()
        else:
            admin=st.session_state["usuario_nome"] == "admin"
            st.sidebar.write("Bem-vindo(a)," + st.session_state["usuario_nome"])
            if admin: IndexUI.menu_admin()
            else: IndexUI.menu_cliente()
            IndexUI.sair_do_sistema()
    
    def main():
        Service.Cliente_criar_Admin()
        IndexUI.sidebar()

IndexUI.main()