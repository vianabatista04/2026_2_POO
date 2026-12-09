
import streamlit as st
import time
from Service.Service import Service


class DistribuirEntregasUI:
    @staticmethod
    def main():
        st.header("Distribuir Pedidos")

        vendas = [
            v for v in Service.Admin_Listar_Vendas()
            if v.getSituacao() != "Pedido entregue"
        ]

        entregadores = Service.Entregador_Listar()

        if not vendas:
            st.info("Não existem pedidos pendentes de distribuição.")
            return

        if not entregadores:
            st.warning("Não existem entregadores cadastrados.")
            return

        venda = st.selectbox(
            "Selecione o pedido",
            vendas,
            format_func=lambda v: (
                f"Pedido {v.getId()} - R$ {v.getT():.2f} "
                f"- {v.getSituacao()}"
            ),
            key="pedido_distribuir"
        )

        entregador = st.selectbox(
            "Selecione o entregador",
            entregadores,
            format_func=lambda e: (
                f"{e.getNome()} - {e.getEmail()}"
            ),
            key="entregador_distribuir"
        )

        cliente = Service.Cliente_Listar_id(venda.getId_C())

        entregador_atual = None

        if venda.getId_E():
            entregador_atual = Service.Entregador_Listar_id(
                venda.getId_E()
            )

        st.divider()
        st.subheader("Dados do pedido selecionado")

        st.write("**Número:**", venda.getId())

        st.write(
            "**Cliente:**",
            cliente.getNome() if cliente else "Cliente removido"
        )

        st.write("**Total:**", f"R$ {venda.getT():.2f}")

        st.write("**Situação atual:**", venda.getSituacao())

        st.write(
            "**Entregador atual:**",
            entregador_atual.getNome()
            if entregador_atual else "Não atribuído"
        )

        st.divider()

        if st.button("Atribuir pedido", type="primary"):
            try:
                Service.Venda_Distribuir_Entrega(
                    venda.getId(),
                    entregador.getId()
                )

                st.success(
                    f"Pedido atribuído a {entregador.getNome()}!"
                )

                time.sleep(2)
                st.rerun()

            except ValueError as erro:
                st.error(erro)
