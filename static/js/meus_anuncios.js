/* =====================================================
   HCJ MOTORS | MEUS ANÚNCIOS
===================================================== */
document.addEventListener("DOMContentLoaded", () => {
    const lista = document.getElementById("lista-anuncios");
    if (!lista) return;
    // Alteração de status dos anúncios.
    lista.addEventListener("click", async (evento) => {
        const botao = evento.target.closest(".btn-status");
        if (!botao || !lista.contains(botao)) return;
        const card = botao.closest(".anuncio-card");
        if (!card) return;
        const anuncioId = card.dataset.id;
        const statusAtual = card.dataset.status;
        const novoStatus = statusAtual === "ativo"
            ? "pausado"
            : "ativo";
        const acao = novoStatus === "pausado"
            ? "pausar"
            : "reativar";
        if (!window.confirm(
            `Deseja realmente ${acao} este anúncio?`
        )) return;

        botao.disabled = true;
        try {
            const resposta = await fetch(
                `/api/anuncios/${anuncioId}/status`,
                {
                    method: "PATCH",
                    credentials: "same-origin",
                    headers: {
                        "Content-Type": "application/json",
                        "Accept": "application/json"
                    },
                    body: JSON.stringify({
                        status: novoStatus
                    })
                }
            );
            const dados = await resposta.json();
            if (resposta.status === 401) {
                window.location.href = "/login";
                return;
            }
            if (!resposta.ok || !dados.sucesso) {
                throw new Error(dados.mensagem || "Não foi possível atualizar o anúncio.");
            }
            // Atualiza a interface com o retorno do Python.
            card.dataset.status = dados.status;
            botao.dataset.status = dados.status;
            const etiqueta = card.querySelector(".anuncio-status");
            if (etiqueta) {
                etiqueta.textContent = dados.status === "ativo"
                    ? "Ativo"
                    : "Pausado";
            }
            botao.textContent = dados.status === "ativo"
                ? "Pausar"
                : "Reativar";
        } catch (erro) {
            window.alert(erro.message);
        } finally {
            botao.disabled = false;
        }
    });
});
