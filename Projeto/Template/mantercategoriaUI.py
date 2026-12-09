import streamlit as st
import pandas as pd
import time
from Service.Service import Service

class ManterCategoriaUI:
    @staticmethod
    def main():
        st.header("Cadastro de Categoria")
        tab1,tab2,tab3,tab4=st.tabs(["Listar","Inserir","Atualizar","Excluir"])
        with tab1:ManterCategoriaUI.Listar()
        with tab2:ManterCategoriaUI.Inserir()
        with tab3:ManterCategoriaUI.Atualizar()
        with tab4:ManterCategoriaUI.Excluir()

    @staticmethod
    def Listar():
        categorias=Service.Categoria_Listar()
        if len(categorias)==0: st.write("Nenhuma categoria cadastrada")
        else:
            list_dic=[]
            for obj in categorias: list_dic.append(obj.to_json())
            df=pd.DataFrame(list_dic)
            st.dataframe(df, use_container_width=True)

    @staticmethod
    def Inserir():
        desc=st.text_input("Informe a descrição")
        if st.button("Inserir"):
            if not desc.strip():
                st.warning("Informe a descrição da categoria.")
            else:
                try:
                    Service.Categoria_Inserir(desc)
                    st.success("Categoria inserida com sucesso")
                    time.sleep(2)
                    st.rerun()
                except ValueError as erro:
                    st.error(erro) 
    
    @staticmethod    
    def Atualizar():
        categorias=Service.Categoria_Listar()
        if len(categorias)==0: st.write("Nenhuma categoria cadastrada")
        else:
            op=st.selectbox("Atualização de Categorias", categorias, key="sb_atualizar_categoria")
            desc=st.text_input("Novo nome",op.getDesc())
            if st.button("Atualizar"):
                try:    
                    id=op.getId()
                    Service.Categoria_Atualizar(id,desc)
                    st.success("Categoria atualizada com sucesso ")
                    time.sleep(2)
                    st.rerun()
                except ValueError as erro:
                    st.error(erro)   

    @staticmethod                
    def Excluir():
        categorias=Service.Categoria_Listar()
        if len(categorias)==0: st.write("Nenhuma categoria cadastrada")
        else:
            op=st.selectbox("Exclusão de Categoria",categorias, key="sb_excluir_categoria")
            if st.button("Excluir"):
                try:
                    id=op.getId()
                    Service.Categoria_Excluir(id)
                    st.success("Categoria excluída com sucesso")
                    time.sleep(2)
                    st.rerun()
                except ValueError as erro:
                    st.error(erro)   