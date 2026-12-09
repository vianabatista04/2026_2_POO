
import streamlit as st
from Service.Service import Service
import time


class AbrirContaEntregadorUI:
    @staticmethod
    def main():
        st.header("Abrir Conta de Entregador")
        nome = st.text_input(
            "Informe o nome",
            key="cad_ent_nome"
        )
        email = st.text_input(
            "Informe o e-mail",
            key="cad_ent_email"
        )
        fone = st.text_input(
            "Informe o telefone",
            key="cad_ent_fone"
        )
        senha = st.text_input(
            "Informe a senha",
            type="password",
            key="cad_ent_senha"
        )
        if st.button("Cadastrar"):
            if not nome or not email or not fone or not senha:
                st.warning("Preencha todos os campos.")
                return
            try:
                Service.Entregador_Inserir(
                    nome, email, fone, senha
                )
                st.success("Conta de entregador criada com sucesso!")
                time.sleep(2)
                st.rerun()
            except ValueError as erro:
                st.error(erro)
