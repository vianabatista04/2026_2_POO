
import streamlit as st
import pandas as pd
import time
from Service.Service import Service


class ManterEntregadorUI:

    @staticmethod
    def main():
        st.header("Cadastro de Entregadores")

        tab1, tab2, tab3, tab4 = st.tabs(
            ["Listar", "Inserir", "Atualizar", "Excluir"]
        )

        with tab1:
            ManterEntregadorUI.Listar()

        with tab2:
            ManterEntregadorUI.Inserir()

        with tab3:
            ManterEntregadorUI.Atualizar()

        with tab4:
            ManterEntregadorUI.Excluir()

    @staticmethod
    def Listar():
        entregadores = Service.Entregador_Listar()

        if len(entregadores) == 0:
            st.write("Nenhum entregador cadastrado")
        else:
            list_dic = []

            for obj in entregadores:
                dados = obj.to_json().copy()
                dados.pop("senha", None)
                list_dic.append(dados)

            df = pd.DataFrame(list_dic)
            st.dataframe(df, use_container_width=True)

    @staticmethod
    def Inserir():
        nome = st.text_input("Informe o nome", key="ent_nome")
        email = st.text_input("Informe o email", key="ent_email")
        fone = st.text_input("Informe o telefone", key="ent_fone")
        senha = st.text_input(
            "Informe a senha",
            type="password",
            key="ent_senha"
        )

        if st.button("Inserir entregador"):
            try:
                Service.Entregador_Inserir(
                    nome, email, fone, senha
                )

                st.success("Entregador inserido com sucesso")
                time.sleep(2)
                st.rerun()

            except ValueError as erro:
                st.error(erro)

    @staticmethod
    def Atualizar():
        entregadores = Service.Entregador_Listar()

        if len(entregadores) == 0:
            st.write("Nenhum entregador cadastrado")
            return

        op = st.selectbox(
            "Atualização de Entregadores",
            entregadores,
            key="sb_atualizar_entregador"
        )

        nome = st.text_input(
            "Informe o novo nome",
            op.getNome(),
            key="atualizar_ent_nome"
        )

        email = st.text_input(
            "Informe o novo email",
            op.getEmail(),
            key="atualizar_ent_email"
        )

        fone = st.text_input(
            "Informe o novo telefone",
            op.getFone(),
            key="atualizar_ent_fone"
        )

        senha = st.text_input(
            "Informe a nova senha (opcional)",
            type="password",
            key="atualizar_ent_senha"
        )

        if st.button("Atualizar entregador"):
            try:
                senha_final = senha if senha else op.getSenha()

                Service.Entregador_Atualizar(
                    op.getId(),
                    nome,
                    email,
                    fone,
                    senha_final
                )

                st.success("Entregador atualizado com sucesso")
                time.sleep(2)
                st.rerun()

            except ValueError as erro:
                st.error(erro)

    @staticmethod
    def Excluir():
        entregadores = Service.Entregador_Listar()

        if len(entregadores) == 0:
            st.write("Nenhum entregador cadastrado")
            return

        op = st.selectbox(
            "Exclusão de Entregadores",
            entregadores,
            key="sb_excluir_entregador"
        )

        if st.button("Excluir entregador"):
            try:
                Service.Entregador_Excluir(op.getId())

                st.success("Entregador excluído com sucesso")
                time.sleep(2)
                st.rerun()

            except ValueError as erro:
                st.error(erro)
