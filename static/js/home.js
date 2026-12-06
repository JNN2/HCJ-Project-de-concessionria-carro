/* =====================================================
   HCJ MOTORS | HOMEPAGE
   CONTROLES DO CARROSSEL
   ===================================================== */
document.addEventListener("DOMContentLoaded", () => {
    const container = document.getElementById("veiculos-destaque");
    const botaoAnterior = document.getElementById("destaques-anterior");
    const botaoProximo = document.getElementById("destaques-proximo");
    if (!container) return;
    // Atualiza a disponibilidade das setas.
    function atualizarControles() {
        const limite = Math.max( 0,container.scrollWidth - container.clientWidth );
        if (botaoAnterior) {
            botaoAnterior.disabled =
                container.scrollLeft <= 2;
        }

        if (botaoProximo) {
            botaoProximo.disabled =
                container.scrollLeft >= limite - 2;
        }
    }

    // Movimenta o carrossel.
    function movimentarCarrossel(direcao) {
        const card = container.querySelector(".veiculo-card");
        if (!card) return;
        const espacamento = parseFloat(
            getComputedStyle(container).columnGap
        ) || 0;

        const distancia =
            card.getBoundingClientRect().width + espacamento;

        const reduzirMovimento = window.matchMedia(
            "(prefers-reduced-motion: reduce)"
        ).matches;

        container.scrollBy({
            left: distancia * direcao,
            behavior: reduzirMovimento ? "instant" : "smooth"
        });
    }

    // Eventos dos botões.
    botaoAnterior?.addEventListener("click", () => {
        movimentarCarrossel(-1);
    });

    botaoProximo?.addEventListener("click", () => {
        movimentarCarrossel(1);
    });

    // Navegação pelo teclado.
    container.addEventListener("keydown", (evento) => {
        if (evento.target !== container) return;
        if (evento.key === "ArrowLeft") {
            evento.preventDefault();
            movimentarCarrossel(-1);
        }
        if (evento.key === "ArrowRight") {
            evento.preventDefault();
            movimentarCarrossel(1);
        }
    });

    // Atualiza os controles durante a navegação.
    container.addEventListener("scroll", atualizarControles, { passive: true });
    window.addEventListener("resize", atualizarControles);
    atualizarControles();
});
