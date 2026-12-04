import streamlit as st
from Service.Service import Service

class ListarVendasUI:
    def main():
        st.header("Vendas Realizadas")
        vendas=Service.Admin_Listar_Vendas()
        if not vendas:
            st.info("Nenhuma venda realizada até o momento")
            return
        dados = []
        for v in vendas:
            cliente = Service.Cliente_Listar_id(v.getId_C())
            dados.append({
                "ID Venda": v.getId(),
                "Data": v.getD().strftime("%d/%m/%Y"),
                "Cliente": cliente.getNome() if cliente else "Cliente removido",
                "Total (R$)": f"R$ {v.getT():.2f}"
            })
        st.dataframe(dados)