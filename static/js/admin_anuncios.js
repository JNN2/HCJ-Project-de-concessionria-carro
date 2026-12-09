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
    const mensagem = document.getElementById("modal-remocao-mensagem");

    let anuncioSelecionado = null;
    // ===================== ABRIR MODAL DE CONFIRMAÇÃO ==============================================
    function abrirModal(botao) {
        anuncioSelecionado = botao.dataset.anuncioId;
        nomeAnuncio.textContent = botao.dataset.anuncioNome;
        vendedorAnuncio.textContent = `Vendedor: ${botao.dataset.anuncioVendedor}`;
        idAnuncio.textContent = `Anúncio #${anuncioSelecionado}`;
        mensagem.hidden = true;
        mensagem.textContent = "";
        modal.showModal();
    }
    // =================================== FECHAR MODAL ==============================================
    function fecharModal() {
        modal.close();
    }
    // ================================ SELECIONAR ANÚNCIO ====================================
    document.addEventListener("click", (evento) => {
        const botao = evento.target.closest("[data-remover-anuncio]");
        if (!botao) {
            return;
        }
        abrirModal(botao);
    });
    // =================================== CANCELAR REMOÇÃO ==========================================
    botaoCancelar.addEventListener(
        "click",
        fecharModal
    );

    botaoFechar.addEventListener(
        "click",
        fecharModal
    );
    // ========================= LIMPAR SELEÇÃO AO FECHAR ======================================
    modal.addEventListener("close", () => {
        anuncioSelecionado = null;
        mensagem.hidden = true;
        mensagem.textContent = "";
    });
    // ========================== CONFIRMAR REMOÇÃO ====================================
    botaoConfirmar.addEventListener("click", () => {
        if (!anuncioSelecionado) {
            return;
        }
        mensagem.textContent = "A remoção ainda não está disponível.";
        mensagem.hidden = false;
    });
});
