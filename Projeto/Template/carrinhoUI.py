
import os
import streamlit as st
from Service.Service import Service
import time

class CarrinhoUI:
    @staticmethod
    def main():
        st.header("Meu Carrinho")
        id_cliente = st.session_state.get("usuario_id")
        if id_cliente is None:
            st.warning("Faça login para acessar o carrinho.")
            return
        st.subheader("Adicionar Produto")
        produtos = [
            p for p in Service.Produto_Listar()
            if p.getEstq() > 0
        ]
        if not produtos:
            st.warning("Não há produtos com estoque disponível.")
        else:
            produto_sel = st.selectbox(
                "Selecione o produto",
                produtos,
                format_func=lambda p: f"{p.getDesc()} - R$ {p.getPreco():.2f} (Estoque: {p.getEstq()})"
            )
            qtd = st.number_input(
                "Quantidade",
                min_value=1,
                max_value=produto_sel.getEstq(),
                step=1
            )
            if st.button("Inserir no Carrinho"):
                try:
                    Service.Carrinho_Inserir(
                        id_cliente,
                        produto_sel.getId(),
                        int(qtd)
                    )
                    st.success("Produto adicionado ao carrinho!")
                    st.rerun()
                except ValueError as erro:
                    st.error(str(erro))
        st.divider()
        st.subheader("Itens no Carrinho")
        carrinho, itens = Service.Carrinho_Visualizar(id_cliente)
        if not itens:
            st.info("Seu carrinho está vazio.")
        else:
            produtos_carrinho = []
            for item in itens:
                prod = Service.Produto_Listar_id(item.getId_P())
                if prod:
                    produtos_carrinho.append((prod, item))
            if not produtos_carrinho:
                st.warning("Não foi possível localizar os produtos do carrinho.")
            else:
                dados = []
                for prod, item in produtos_carrinho:
                    dados.append({
                        "Produto": prod.getDesc(),
                        "Qtd": item.getQtd(),
                        "Preço Unit.": f"R$ {item.getPreco():.2f}",
                        "Subtotal": f"R$ {item.getQtd() * item.getPreco():.2f}"
                    })
                st.dataframe(dados, use_container_width=True)
                st.subheader("Imagens dos Produtos")
                colunas = st.columns(3)
                for i, (prod, item) in enumerate(produtos_carrinho):
                    with colunas[i % 3]:
                        img = prod.getImagem()
                        if img and os.path.exists(img):
                            st.image(img, use_container_width=True)
                        else:
                            st.info("Imagem não disponível")
                        st.write(f"**{prod.getDesc()}**")
                        st.write(f"Quantidade: {item.getQtd()}")
                        st.write(
                            f"Subtotal: R$ {item.getQtd() * item.getPreco():.2f}"
                        )
                st.markdown(
                    f"### Total do Carrinho: R$ {carrinho.getT():.2f}"
                )
                if st.button("Comprar o Carrinho", type="primary"):
                    try:
                        Service.Carrinho_Comprar(id_cliente)
                        st.success("Compra realizada com sucesso!")
                        time.sleep(1.5)
                        st.rerun()
                    except ValueError as erro:
                        st.error(str(erro))