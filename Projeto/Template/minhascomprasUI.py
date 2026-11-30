import streamlit as st
from Service.Service import Service

class MinhasComprasUI:
    @staticmethod
    def main():
        st.header("Minhas Compras")
        id_cliente = st.session_state["usuario_id"] 
        compras = Service.Venda_listar_minhas_compras(id_cliente)
        if not compras:
            st.info("Você ainda não realizou nenhuma compra.")
            return
        dados = []
        for v in compras:
            dados.append({
                "Pedido Nº": v.getId(),
                "Data": v.getD().strftime("%d/%m/%Y"),
                "Total Pago": f"R$ {v.getT():.2f}"
            })
        st.dataframe(dados)