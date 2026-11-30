import streamlit as st
from Service.Service import Service

class LoginUI:
    def main():
        st.header("Entrar no Sistema")
        email=st.text_input("Informe o email")
        senha=st.text_input("Informe o senha", type="password")
        if st.button("Entrar"):
            c=Service.Cliente_Autenticar(email,senha)
            if c == None: st.write("E-mail ou senha inválidos")
            else:
                st.session_state["usuario_id"]=c["id"]
                st.session_state["usuario_nome"]=c["nome"]
                st.rerun()