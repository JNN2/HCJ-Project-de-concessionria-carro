document.addEventListener("DOMContentLoaded", () => {
    const modal = document.getElementById("modal-remover-anuncio");
    if (!modal) {
        return;
    }
    const nomeAnuncio = document.getElementById("modal-anuncio-nome");
    const vendedorAnuncio = document.getElementById("modal-anuncio-vendedor");
    const idAnuncio = document.getElementById("modal-anuncio-id");
    const botaoFechar = document.getElementById("fechar-modal-remocao");
    const botaoCancelar = document.getElementById("cancelar-remocao");
    const botaoConfirmar = document.getElementById("confirmar-remocao");
    const textoConfirmar = document.getElementById("confirmar-remocao-texto");
    const mensagem = document.getElementById("modal-remocao-mensagem");

    let anuncioSelecionado = null;
    let urlRemocao = null;
    let processando = false;
    // ======================================= ABRIR MODAL =============================================
    function abrirModal(botao) {
        anuncioSelecionado = botao.dataset.anuncioId;
        urlRemocao = botao.dataset.removerUrl;
        nomeAnuncio.textContent = botao.dataset.anuncioNome;
        vendedorAnuncio.textContent = `Vendedor: ${botao.dataset.anuncioVendedor}`;
        idAnuncio.textContent = `Anúncio #${anuncioSelecionado}`;
        mensagem.hidden = true;
        mensagem.textContent = "";
        modal.showModal();
    }
    // ================================================= FECHAR MODAL ================================================
    function fecharModal() {
        if (processando) {
            return;
        }
        modal.close();
    }
    // ============================================= CONTROLAR PROCESSAMENTO ==============================================
    function definirProcessamento(estado) {
        processando = estado;
        botaoConfirmar.disabled = estado;
        botaoCancelar.disabled = estado;
        botaoFechar.disabled = estado;
        textoConfirmar.textContent = estado
            ? "Removendo..."
            : "Confirmar remoção";
        modal.setAttribute(
            "aria-busy",
            String(estado)
        );
    }
    // ====================================== EXIBIR MENSAGEM DE ERRO ========================================
    function exibirErro(texto) {
        mensagem.textContent = texto;
        mensagem.hidden = false;
    }
    // ===================================== SOLICITAR REMOÇÃO ==========================================
    async function removerAnuncio() {
        if (
            !anuncioSelecionado ||
            !urlRemocao ||
            processando
        ) {
            return;
        }
        definirProcessamento(true);
        mensagem.hidden = true;
        mensagem.textContent = "";
        let sucesso = false;
        try {
            const resposta = await fetch(urlRemocao, {
                method: "POST",
                credentials: "same-origin",
                headers: {
                    "Accept": "application/json"
                }
            });
            if (resposta.redirected) {
                throw new Error(
                    "Sua sessão pode ter expirado. Entre novamente."
                );
            }

            if (resposta.status === 403) {
                throw new Error("Você não possui permissão para remover anúncios.");
            }
            if (resposta.status === 404) {
                throw new Error("Anúncio ou rota de remoção não encontrado.");
            }
            const tipoConteudo =
                resposta.headers.get("content-type") || "";
            if (!tipoConteudo.includes("application/json")) {
                throw new Error("O servidor retornou uma resposta inesperada.");
            }
            const dados = await resposta.json();
            if (!resposta.ok || dados.sucesso !== true) {
                throw new Error(dados.mensagem || "Não foi possível remover o anúncio.");
            }
            sucesso = true;
            // Atualiza a tabela e os indicadores
            // somente após a confirmação do servidor.
            window.location.reload();
        } catch (erro) {
            exibirErro(erro.message || "Ocorreu um erro ao remover o anúncio.");
        } finally {
            if (!sucesso) {
                definirProcessamento(false);
            }
        }
    }
    // =================================== SELECIONAR ANÚNCIO ==================================
    document.addEventListener("click", (evento) => {
        const botao = evento.target.closest(
            "[data-remover-anuncio]"
        );
        if (!botao || processando) {
            return;
        }
        abrirModal(botao);
    });

    // ============================== EVENTOS DO MODAL ==============================================
    botaoCancelar.addEventListener(
        "click",
        fecharModal
    );
    botaoFechar.addEventListener(
        "click",
        fecharModal
    );
    botaoConfirmar.addEventListener(
        "click",
        removerAnuncio
    );
    modal.addEventListener("cancel", (evento) => {
        if (processando) {evento.preventDefault();}
    });
    modal.addEventListener("close", () => {
        anuncioSelecionado = null;
        urlRemocao = null;
        mensagem.hidden = true;
        mensagem.textContent = "";
        definirProcessamento(false);
    });
});
