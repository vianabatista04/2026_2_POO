import streamlit as st
import pandas as pd
import time
from Service.Service import Service

class ManterProdutoUI:
    def main():
        st.header("Cadastro de Produtos")
        tab1,tab2,tab3,tab4=st.tabs(["Listar","Inserir","Atualizar","Excluir"])
        with tab1:ManterProdutoUI.Listar()
        with tab2:ManterProdutoUI.Inserir()
        with tab3:ManterProdutoUI.Atualizar()
        with tab4:ManterProdutoUI.Excluir()

    def Listar():
        produtos=Service.Produto_Listar()
        if len(produtos)==0: st.write("Nenhum produto cadastrado")
        else:
            list_dic=[]
            for obj in produtos: list_dic.append(obj.to_json())
            df=pd.DataFrame(list_dic)
            st.dataframe(df)
    
    def Inserir():
        desc=st.text_input("Informe o descrição")
        preco = st.number_input("Informe o preço", value=0.0, min_value=0.0, step=1.0, format="%.2f", key="ins_prod_preco")
        estq = st.number_input("Informe o estoque", value=0, min_value=0, step=1, key="ins_prod_estq")
        categorias=Service.Categoria_Listar()
        cat=st.selectbox("Informe a categoria", categorias, key="sb_inserir_cat_prod")
        if st.button("Inserir"):
            try:
                id_cat=cat.getId() if cat is not None else None
                Service.Produto_Inserir(desc,preco,estq,id_cat)
                st.success("Produto inserido com sucesso")
                time.sleep(2)
                st.rerun()
            except ValueError as erro:
                st.error(erro)
    
    def Atualizar():
        produtos=Service.Produto_Listar()
        if len(produtos)==0: st.write("Nenhum produto cadastrado")
        else:
            op=st.selectbox("Atualização de Produtos", produtos, key="sb_atualizar_prod")
            desc=st.text_input("Nova descrição", op.getDesc())
            preco = st.number_input("Novo preço", value=float(op.getPreco()), min_value=0.0, step=1.0, format="%.2f", key="att_prod_preco")
            estq = st.number_input("Novo estoque", value=int(op.getEstq()), min_value=0, step=1, key="att_prod_estq")   
            categorias=Service.Categoria_Listar()
            id_cat=[c.getId() for c in categorias]
            idx_cat=id_cat.index(op.getId_Cat()) if op.getId_Cat() in id_cat else 0
            cat=st.selectbox("Nova categoria", categorias,index=idx_cat ,key="sb_atualizar_cat_prod") 
            if st.button("Atualizar"):
                try:
                    id=op.getId()
                    id_categoria=cat.getId() if cat is not None else None
                    Service.Produto_Atualizar(id,desc,preco,estq,id_categoria)
                    st.success("Produto atualizado com sucesso ")
                    time.sleep(2)
                    st.rerun()
                except ValueError as erro:
                    st.error(erro)
    
    def Excluir():
        produtos=Service.Produto_Listar()
        if len(produtos)==0: st.write("Nenhuma produto cadastrado")
        else:
            op=st.selectbox("Exclusão de Produto",produtos, key="sb_excluir_prod")
            if st.button("Excluir"):
                try:    
                    id=op.getId()
                    Service.Produto_Excluir(id)
                    st.success("Produto excluído com sucesso")
                    time.sleep(2)
                    st.rerun()  
                except ValueError as erro:
                    st.error(erro)