
import os
import streamlit as st
from Service.Service import Service


class MinhasEntregasUI:
    @staticmethod
    def main():
        st.header("Minhas Entregas")

        id_entregador = st.session_state["usuario_id"]

        entregas = Service.Entregador_Listar_Entregas(
            id_entregador
        )

        if len(entregas) == 0:
            st.info("Você não possui entregas atribuídas.")
            return

        for venda in entregas:
            st.divider()

            st.subheader(f"Pedido nº {venda.getId()}")

            st.write("**Data:**", venda.getD())
            st.write("**Total:**", f"R$ {venda.getT():.2f}")
            st.write("**Situação:**", venda.getSituacao())

            itens = Service.Venda_Listar_Itens(venda.getId())

            st.write("**Produtos:**")

            colunas = st.columns(3)

            for i, item in enumerate(itens):
                produto = Service.Produto_Listar_id(
                    item.getId_P()
                )

                if produto:
                    with colunas[i % 3]:
                        imagem = produto.getImagem()

                        if imagem and os.path.exists(imagem):
                            st.image(
                                imagem,
                                use_container_width=True
                            )
                        else:
                            st.info("Imagem não disponível")

                        st.write(f"**{produto.getDesc()}**")
                        st.write(f"Quantidade: {item.getQtd()}")

            if venda.getSituacao() != "Pedido entregue":
                if st.button(
                    "Confirmar entrega",
                    key=f"entrega_{venda.getId()}",
                    type="primary"
                ):
                    try:
                        Service.Entregador_Confirmar_Entrega(
                            venda.getId(),
                            id_entregador
                        )

                        st.success(
                            "Entrega confirmada com sucesso!"
                        )
                        st.rerun()

                    except ValueError as erro:
                        st.error(erro)

            else:
                st.success("Este pedido já foi entregue.")
