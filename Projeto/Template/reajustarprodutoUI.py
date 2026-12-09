import streamlit as st
import pandas as pd
import time
from Service.Service import Service

class ReajustarProdutoUI:
    @staticmethod    
    def main():
        st.header("Reajuste de Produtos")
        ReajustarProdutoUI.Reajustar()

    @staticmethod
    def Reajustar():
        produtos=Service.Produto_Listar()
        if len(produtos)==0:
            st.write("Nenhum produto cadastrado")
        else:
            list_dic=[obj.to_json() for obj in produtos]
            st.dataframe(pd.DataFrame(list_dic))
            percentual=st.number_input("Informe o percentual de reajuste (%)", step=1.0, format="%.2f")
            if st.button("Reajustar"):
                try:    
                    Service.Produto_Reajustar(percentual)
                    st.success("Preços reajustados com sucesso")
                    time.sleep(2)
                    st.rerun()
                except ValueError as erro:
                    st.error(erro)    
