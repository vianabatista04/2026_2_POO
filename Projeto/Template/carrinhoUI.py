import streamlit as st
from Service.Service import Service
import time

class CarrinhoUI:
    @staticmethod
    def main():
        st.header("Meu Carrinho")
        id_cliente = st.session_state.get("usuario_id")
        st.subheader("Adicionar Produto")
        produtos = [p for p in Service.Produto_Listar() if p.getEstq() > 0]
        if not produtos:
            st.warning("Não há produtos com estoque disponível.")
        else:
            produto_sel = st.selectbox(
                "Selecione o produto",
                produtos,
                format_func=lambda p: f"{p.getDesc()} - R$ {p.getPreco():.2f} (Estoque: {p.getEstq()})"
            )
            qtd = st.number_input("Quantidade", min_value=1, max_value=produto_sel.getEstq(), step=1)
            if st.button("Inserir no Carrinho"):
                try:
                    Service.Carrinho_Inserir(id_cliente, produto_sel.getId(), int(qtd))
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
            dados = []
            for item in itens:
                prod = Service.Produto_Listar_id(item.getId_P())
                dados.append({
                    "Produto": prod.getDesc() if prod else f"ID {item.getId_P()}",
                    "Qtd": item.getQtd(),
                    "Preço Unit.": f"R$ {item.getPreco():.2f}",
                    "Subtotal": f"R$ {item.getQtd() * item.getPreco():.2f}"
                })
            st.dataframe(dados)
            st.markdown(f"### Total do Carrinho: R$ {carrinho.getT():.2f}")
            if st.button("Comprar o Carrinho", type="primary"):
                try:
                    Service.Carrinho_Comprar(id_cliente)
                    st.success("Compra realizada com sucesso!")
                    time.sleep(1.5)
                    st.rerun()
                except ValueError as erro:
                    st.error(str(erro))