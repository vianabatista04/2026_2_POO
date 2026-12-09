import streamlit as st
from Service.Service import Service

class AvaliarProdutoUI:
    @staticmethod
    def main():
        st.header("Avaliar Produtos")
        id_cliente = st.session_state["usuario_id"]

        compras = Service.Cliente_Listar_Compras(id_cliente)
        if not compras:
            st.info("Você ainda não realizou nenhuma compra.")
            return

        # Filtra apenas produtos de pedidos com status "Pedido entregue"
        produtos_entregues = {}
        for venda in compras:
            if venda.getSituacao() == "Pedido entregue":
                itens = Service.Venda_Listar_Itens(venda.getId())
                for item in itens:
                    prod = Service.Produto_Listar_id(item.getId_P())
                    if prod:
                        produtos_entregues[prod.getId()] = prod

        if not produtos_entregues:
            st.info("Você só pode avaliar produtos de pedidos que já foram entregues.")
            return

        lista_prods = list(produtos_entregues.values())

        with st.form("form_avaliacao"):
            produto_selecionado = st.selectbox(
                "Selecione o produto entregue para avaliar",
                lista_prods,
                format_func=lambda p: p.getDesc()
            )
            nota = st.slider("Nota (1 a 5)", min_value=1, max_value=5, value=5)
            comentario = st.text_area(
                "Comentário (opcional)",
                placeholder="Escreva sua opinião sobre o produto..."
            )
            enviar = st.form_submit_button("Salvar Avaliação")

            if enviar:
                try:
                    Service.Avaliacao_Inserir(
                        id_cliente,
                        produto_selecionado.getId(),
                        int(nota),
                        comentario
                    )
                    st.success("Avaliação salva com sucesso!")
                    st.rerun()
                except ValueError as e:
                    st.error(str(e))
                except Exception as e:
                    st.error(f"Erro inesperado: {e}")

        st.divider()
        st.subheader(f"Avaliações de: {produto_selecionado.getDesc()}")

        # Usa exatamente o método Avaliacao_Listar_Produto do seu Service
        avaliacoes = Service.Avaliacao_Listar_Produto(produto_selecionado.getId())
        if not avaliacoes:
            st.info("Este produto ainda não possui avaliações.")
        else:
            for av in avaliacoes:
                cliente = Service.Cliente_Listar_id(av.getId_C())
                nome_cliente = cliente.getNome() if cliente else f"Cliente #{av.getId_C()}"
                st.write(f"**{nome_cliente}** — {'⭐' * av.getNota()} ({av.getNota()}/5)")
                if av.getComentario():
                    st.write(f"_{av.getComentario()}_")
                st.divider()