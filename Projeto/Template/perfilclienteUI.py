import streamlit as st
from Service.Service import Service
import time

class PerfilClienteUI:
    @staticmethod    
    def main():
        st.header("Meus Dados")
        op = Service.Cliente_Listar_id(st.session_state["usuario_id"])
        if op is None:
            st.error("Cliente não encontrado.")
            return
        eh_admin = (op.getEmail() == "admin")
        nome = st.text_input("Informe o novo nome", op.getNome())
        email = st.text_input("Informe o novo email", op.getEmail(), disabled=eh_admin)
        fone = st.text_input("Informe o novo telefone", op.getFone())
        senha = st.text_input("Informe a nova senha (deixe vazio para manter a atual)", type="password")
        if st.button("Atualizar"):
            try:    
                id = op.getId()
                senha_final=senha if senha else op.getSenha()
                Service.Cliente_Atualizar(id, nome, email, fone, senha)
                st.success("Cliente atualizado com sucesso ")
                time.sleep(2)
                st.rerun()
            except ValueError as erro:
                st.error(erro)           