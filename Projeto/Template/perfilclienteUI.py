import streamlit as st
from Service.Service import Service
import time

class PerfilClienteUI:
    def main():
        st.header("Meus Dados")
        op = Service.Cliente_Listar_id(st.session_state["usuario_id"])
        eh_admin = (op.getEmail() == "admin")
        nome = st.text_input("Informe o novo nome", op.getNome())
        email = st.text_input("Informe o novo email", op.getEmail(), disabled=eh_admin)
        fone = st.text_input("Informe o novo telefone", op.getFone())
        senha = st.text_input("Informe a nova senha", op.getSenha(), type="password")
        if st.button("Atualizar"):
            try:    
                id = op.getId()
                Service.Cliente_Atualizar(id, nome, email, fone, senha)
                st.success("Cliente atualizado com sucesso ")
                time.sleep(2)
                st.rerun()
            except ValueError as erro:
                st.error(erro)           