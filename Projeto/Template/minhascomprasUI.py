import os
import streamlit as st
from Service.Service import Service

class MinhasComprasUI:
    @staticmethod
    def main():
        st.header("Minhas Compras")
        id_cliente = st.session_state["usuario_id"]
        compras = Service.Cliente_Listar_Compras(id_cliente)
        if not compras:
            st.info("Você ainda não realizou nenhuma compra.")
            return
        for v in compras:
            entregador = None
            if v.getId_E():
                entregador = Service.Entregador_Listar_id(v.getId_E())
            st.divider()
            st.subheader(f"Pedido Nº {v.getId()}")
            st.write("**Data:**", v.getD().strftime("%d/%m/%Y"))
            st.write("**Total pago:**", f"R$ {v.getT():.2f}")
            st.write("**Situação:**", v.getSituacao())
            st.write(
                "**Entregador:**",
                entregador.getNome() if entregador else "Aguardando atribuição"
            )
            st.markdown("**Produtos do pedido**")
            itens = Service.Venda_Listar_Itens(v.getId())
            if not itens:
                st.info("Não foram encontrados produtos neste pedido.")
                continue
            colunas = st.columns(3)
            prod_encontrado=0
            for i, item in enumerate(itens):
                produto = Service.Produto_Listar_id(item.getId_P())
                if produto:
                    prod_encontrado+=1
                    with colunas[i % 3]:
                        imagem = produto.getImagem()
                        if imagem and os.path.exists(imagem):
                            st.image(imagem, use_container_width=True)
                        else:
                            st.info("Imagem não disponível")
                        st.write(f"**{produto.getDesc()}**")
                        st.write(f"Quantidade: {item.getQtd()}")
                        st.write(
                            f"Preço unitário: R$ {item.getPreco():.2f}"
                        )
                        st.write(
                            f"Subtotal: R$ {item.getQtd() * item.getPreco():.2f}"
                        )
            if prod_encontrado==0:
                st.warning("Não foi possível localizar os produtos deste pedido.")
