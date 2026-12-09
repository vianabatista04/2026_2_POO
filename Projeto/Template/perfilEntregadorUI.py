
import streamlit as st
from Service.Service import Service
import time


class PerfilEntregadorUI:
    @staticmethod
    def main():
        st.header("Meus Dados")
        op = Service.Entregador_Listar_id(
            st.session_state["usuario_id"]
        )
        if op is None:
            st.error("Entregador não encontrado.")
            return
        nome = st.text_input(
            "Informe o novo nome",
            op.getNome(),
            key="perfil_ent_nome"
        )
        email = st.text_input(
            "Informe o novo email",
            op.getEmail(),
            key="perfil_ent_email"
        )
        fone = st.text_input(
            "Informe o novo telefone",
            op.getFone(),
            key="perfil_ent_fone"
        )
        senha = st.text_input(
            "Informe a nova senha (deixe vazio para manter a atual)",
            type="password",
            key="perfil_ent_senha"
        )
        if st.button("Atualizar"):
            try:
                id = op.getId()
                senha_final = senha if senha else op.getSenha()
                Service.Entregador_Atualizar(
                    id, nome, email, fone, senha_final
                )
                st.success("Entregador atualizado com sucesso!")
                time.sleep(2)
                st.rerun()
            except ValueError as erro:
                st.error(erro)
