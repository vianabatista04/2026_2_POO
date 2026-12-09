
import streamlit as st
from Service.Service import Service


class ListarVendasUI:
    @staticmethod
    def main():
        st.header("Vendas Realizadas")
        vendas = Service.Admin_Listar_Vendas()
        if not vendas:
            st.info("Nenhuma venda realizada até o momento.")
            return
        dados = []
        for v in vendas:
            cliente = Service.Cliente_Listar_id(v.getId_C())
            entregador = None
            if v.getId_E():
                entregador = Service.Entregador_Listar_id(
                    v.getId_E()
                )
            dados.append({
                "ID Venda": v.getId(),
                "Data": v.getD().strftime("%d/%m/%Y"),
                "Cliente": cliente.getNome() if cliente else "Cliente removido",
                "Total (R$)": f"R$ {v.getT():.2f}",
                "Entregador": entregador.getNome() if entregador else "Não atribuído",
                "Situação": v.getSituacao()
            })
        st.dataframe(
            dados,
            use_container_width=True
        )
