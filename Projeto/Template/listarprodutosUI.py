import os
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
        st.subheader("Lista de Produtos")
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
        st.dataframe(dados, use_container_width=True)
        st.divider()
        st.subheader("Imagens dos Produtos")
        colunas = st.columns(3)
        for i, p in enumerate(produtos):
            img = p.getImagem()
            with colunas[i % 3]:
                if img and os.path.exists(img):
                    st.image(img, use_container_width=True)
                else:
                    st.info("Imagem não disponível")

                st.write(f"**{p.getDesc()}**")
                st.write(f"Preço: R$ {p.getPreco():.2f}")
                st.write(f"Estoque: {p.getEstq()}")
