import streamlit as st
import pandas as pd
import time
import os
import uuid
from Service.Service import Service


PASTA_IMAGENS = "imagens"


def _salvar_imagem(arquivo_upload):
    if arquivo_upload is None:
        return None

    os.makedirs(PASTA_IMAGENS, exist_ok=True)

    extensao = os.path.splitext(arquivo_upload.name)[1].lower()
    nome_arquivo = f"{uuid.uuid4().hex}{extensao}"
    caminho = os.path.join(PASTA_IMAGENS, nome_arquivo)

    with open(caminho, "wb") as f:
        f.write(arquivo_upload.getbuffer())

    return caminho


def _excluir_imagem_se_nao_utilizada(caminho, id_produto):
    if not caminho or not os.path.exists(caminho):
        return

    produtos = Service.Produto_Listar()

    for produto in produtos:
        if (
            produto.getId() != id_produto
            and produto.getImagem() == caminho
        ):
            return

    os.remove(caminho)


class ManterProdutoUI:

    @staticmethod
    def main():
        st.header("Cadastro de Produtos")

        tab1, tab2, tab3, tab4 = st.tabs(
            ["Listar", "Inserir", "Atualizar", "Excluir"]
        )

        with tab1:
            ManterProdutoUI.Listar()

        with tab2:
            ManterProdutoUI.Inserir()

        with tab3:
            ManterProdutoUI.Atualizar()

        with tab4:
            ManterProdutoUI.Excluir()

    @staticmethod
    def Listar():
        produtos = Service.Produto_Listar()

        if not produtos:
            st.info("Nenhum produto cadastrado.")
            return

        dados = []

        for obj in produtos:
            dados.append({
                "ID": obj.getId(),
                "Descrição": obj.getDesc(),
                "Preço": f"R$ {obj.getPreco():.2f}",
                "Estoque": obj.getEstq(),
                "Categoria": obj.getId_Cat()
            })

        st.subheader("Lista de Produtos")
        df = pd.DataFrame(dados)
        st.dataframe(df, use_container_width=True)

        st.subheader("Imagens dos Produtos")

        colunas = st.columns(3)

        for i, obj in enumerate(produtos):
            with colunas[i % 3]:
                imagem = obj.getImagem()

                if imagem and os.path.exists(imagem):
                    st.image(imagem, use_container_width=True)
                else:
                    st.info("Imagem não disponível.")

                st.write(f"**{obj.getDesc()}**")

    @staticmethod
    def Inserir():
        st.subheader("Inserir Produto")

        desc = st.text_input("Informe a descrição")

        preco = st.number_input(
            "Informe o preço",
            value=0.0,
            min_value=0.0,
            step=1.0,
            format="%.2f",
            key="ins_prod_preco"
        )

        estq = st.number_input(
            "Informe o estoque",
            value=0,
            min_value=0,
            step=1,
            key="ins_prod_estq"
        )

        categorias = Service.Categoria_Listar()

        if not categorias:
            st.warning("Cadastre uma categoria antes de inserir produtos.")
            return

        cat = st.selectbox(
            "Informe a categoria",
            categorias,
            key="sb_inserir_cat_prod"
        )

        img_upload = st.file_uploader(
            "Imagem do produto",
            type=["png", "jpg", "jpeg", "webp"],
            key="ins_prod_img"
        )

        if st.button("Inserir"):
            imagem = None

            try:
                imagem = _salvar_imagem(img_upload)

                Service.Produto_Inserir(
                    desc,
                    preco,
                    estq,
                    cat.getId(),
                    imagem if imagem else ""
                )

                st.success("Produto inserido com sucesso!")
                time.sleep(1)
                st.rerun()

            except (ValueError, OSError) as erro:
                if imagem and os.path.exists(imagem):
                    os.remove(imagem)

                st.error(f"Erro ao inserir produto: {erro}")

    @staticmethod
    def Atualizar():
        st.subheader("Atualizar Produto")

        produtos = Service.Produto_Listar()

        if not produtos:
            st.info("Nenhum produto cadastrado.")
            return

        op = st.selectbox(
            "Selecione o produto",
            produtos,
            key="sb_atualizar_prod"
        )

        id_produto = op.getId()

        desc = st.text_input(
            "Nova descrição",
            value=op.getDesc(),
            key=f"att_prod_desc_{id_produto}"
        )

        preco = st.number_input(
            "Novo preço",
            value=float(op.getPreco()),
            min_value=0.0,
            step=1.0,
            format="%.2f",
            key=f"att_prod_preco_{id_produto}"
        )

        estq = st.number_input(
            "Novo estoque",
            value=int(op.getEstq()),
            min_value=0,
            step=1,
            key=f"att_prod_estq_{id_produto}"
        )

        categorias = Service.Categoria_Listar()

        if not categorias:
            st.warning("Não existem categorias cadastradas.")
            return

        ids_categorias = [c.getId() for c in categorias]

        indice_categoria = (
            ids_categorias.index(op.getId_Cat())
            if op.getId_Cat() in ids_categorias
            else 0
        )

        cat = st.selectbox(
            "Nova categoria",
            categorias,
            index=indice_categoria,
            key=f"att_prod_cat_{id_produto}"
        )

        imagem_atual = op.getImagem()

        if imagem_atual and os.path.exists(imagem_atual):
            st.image(
                imagem_atual,
                caption="Imagem atual",
                width=150
            )
        else:
            st.info("O produto não possui imagem disponível.")

        img_upload = st.file_uploader(
            "Nova imagem (opcional)",
            type=["png", "jpg", "jpeg", "webp"],
            key=f"att_prod_img_{id_produto}"
        )

        if st.button("Atualizar"):
            nova_imagem = None

            try:
                nova_imagem = _salvar_imagem(img_upload)

                imagem_final = (
                    nova_imagem
                    if nova_imagem is not None
                    else imagem_atual
                )

                Service.Produto_Atualizar(
                    id_produto,
                    desc,
                    preco,
                    estq,
                    cat.getId(),
                    imagem_final
                )

                # Só exclui a imagem antiga depois da atualização.
                if nova_imagem is not None:
                    _excluir_imagem_se_nao_utilizada(
                        imagem_atual,
                        id_produto
                    )

                st.success("Produto atualizado com sucesso!")
                time.sleep(1)
                st.rerun()

            except (ValueError, OSError) as erro:
                # Se a atualização falhar, remove a imagem nova.
                if nova_imagem and os.path.exists(nova_imagem):
                    os.remove(nova_imagem)

                st.error(f"Erro ao atualizar produto: {erro}")

    @staticmethod
    def Excluir():
        st.subheader("Excluir Produto")

        produtos = Service.Produto_Listar()

        if not produtos:
            st.info("Nenhum produto cadastrado.")
            return

        op = st.selectbox(
            "Selecione o produto para excluir",
            produtos,
            key="sb_excluir_prod"
        )

        imagem = op.getImagem()

        if imagem and os.path.exists(imagem):
            st.image(
                imagem,
                caption="Imagem do produto",
                width=150
            )

        if st.button("Excluir"):
            try:
                id_produto = op.getId()

                Service.Produto_Excluir(id_produto)

                # A imagem só é apagada se não estiver sendo utilizada.
                _excluir_imagem_se_nao_utilizada(
                    imagem,
                    id_produto
                )

                st.success("Produto excluído com sucesso!")
                time.sleep(1)
                st.rerun()

            except (ValueError, OSError) as erro:
                st.error(f"Erro ao excluir produto: {erro}")
