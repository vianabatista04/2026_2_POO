import streamlit as st
from Service.Service import Service
import time

class AbrirContaUI:
    @staticmethod
    def main():
        st.header("Abrir Conta no Sistema")
        nome=st.text_input("Informe o nome")
        email=st.text_input("Informe o e-mail")
        fone=st.text_input("Informe o telefone")
        senha=st.text_input("Informe a senha", type="password")
        if st.button("Inserir"):
            if not nome.strip() or not email.strip() or not fone.strip() or not senha.strip():
                st.warning("Preencha todos os campos.")
            else:
                try:
                    Service.Cliente_Inserir(nome, email, fone, senha)
                    st.success("Conta criada com sucesso")
                    time.sleep(2)
                    st.rerun()
                except ValueError as erro:
                    st.error(erro)          