import streamlit as st
import pandas as pd
import time
from Service.Service import Service

class ManterClienteUI:
    @staticmethod    
    def main():
        st.header("Cadastro de Clientes")
        tab1,tab2,tab3,tab4=st.tabs(["Listar","Inserir","Atualizar","Excluir"])
        with tab1:ManterClienteUI.Listar()
        with tab2:ManterClienteUI.Inserir()
        with tab3:ManterClienteUI.Atualizar()
        with tab4:ManterClienteUI.Excluir()

    @staticmethod
    def Listar():
        clientes=Service.Cliente_Listar()
        if len(clientes)==0: st.write("Nenhum cliente cadastrado")
        else:
            list_dic=[]
            for obj in clientes: list_dic.append(obj.to_json())
            df=pd.DataFrame(list_dic)
            st.dataframe(df)

    @staticmethod    
    def Inserir():
        nome=st.text_input("Informe o nome")
        email=st.text_input("Informe o email")
        fone=st.text_input("Informe o telefone")
        senha=st.text_input("Informe a senha", type="password")
        if st.button("Inserir"):
            try:
                Service.Cliente_Inserir(nome,email,fone,senha)
                st.success("Cliente inserido com sucesso")
                time.sleep(2)
                st.rerun()
            except ValueError as erro:
                st.error(erro)   

    @staticmethod    
    def Atualizar():
        clientes = Service.Cliente_Listar()
        if len(clientes) == 0:
            st.write("Nenhum cliente cadastrado")
        else:
            op = st.selectbox("Atualização de Clientes", clientes, key="sb_atualizar_cliente")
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
    
    @staticmethod
    def Excluir():
        clientes=Service.Cliente_Listar()
        if len(clientes)==0: st.write("Nenhum cliente cadastrado")
        else:
            op=st.selectbox("Exclusão de Clientes",clientes, key="sb_excluir_cliente")
            if st.button("Excluir"):
                try:
                    id=op.getId()
                    Service.Cliente_Excluir(id)
                    st.success("Cliente excluído com sucesso")
                    time.sleep(2)
                    st.rerun()
                except ValueError as erro:
                    st.error(erro)   