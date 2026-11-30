import streamlit as st
from Service.Service import Service

class CarrinhoUI:
    @staticmethod
    def main():
        st.header("Meu Carrinho")
        id_cliente = st.session_state["usuario_id"]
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
                    Service.Venda_inserir_item(id_cliente, produto_sel.getId(), int(qtd))
                    st.success("Produto adicionado ao carrinho!")
                    st.rerun()
                except ValueError as erro:
                    st.error(str(erro))
        st.divider()
        st.subheader("Itens no Carrinho")
        carrinho, itens = Service.Venda_visualizar_carrinho(id_cliente)
        if not itens:
            st.info("Seu carrinho está vazio.")
        else:
            st.dataframe(itens)
            st.markdown(f"### Total do Carrinho: R$ {carrinho.getT():.2f}")
            if st.button("Comprar o Carrinho", type="primary"):
                try:
                    Service.Venda_comprar_carrinho(id_cliente)
                    st.success("Compra realizada com sucesso!")
                    st.rerun()
                except ValueError as erro:
                    st.error(str(erro))