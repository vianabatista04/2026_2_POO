import streamlit as st
from Service.Service import Service

class ListarProdutosUI:
    @staticmethod
    def main():
        st.header("Produtos Disponíveis")
        produtos = Service.Produto_Listar()
        if not produtos:
            st.info("Nenhum produto cadastrado no momento.")
            return

        dados = []
        for p in produtos:
            cat = Service.Categoria_Listar_id(p.getId_Cat())
            dados.append({
                "ID": p.getId(),
                "Descrição": p.getDesc(),
                "Categoria": cat.getDesc() if cat else "", 
                "Preço": f"R$ {p.getPreco():.2f}",
                "Estoque": p.getEstq()
            })
        st.dataframe(dados)