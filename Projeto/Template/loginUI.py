import streamlit as st
from Service.Service import Service

class LoginUI:
    @staticmethod
    def main():
        st.header("Entrar no Sistema")
        email=st.text_input("Informe o email")
        senha=st.text_input("Informe a senha", type="password")
        if st.button("Entrar"):
            if not email.strip() or not senha.strip():
                st.warning("Informe o e-mail e a senha")
            else:
                c=Service.Cliente_Autenticar(email,senha)
                if c is None: 
                    st.error("E-mail ou senha inválidos")
                else:
                    st.session_state["usuario_id"]=c["id"]
                    st.session_state["usuario_nome"]=c["nome"]
                    st.session_state["usuario_tipo"]=c["tipo"]
                    st.rerun()