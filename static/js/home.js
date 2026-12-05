/*
 * HCJ Motors — Homepage
 * Task #30 — Integração da homepage com a API
 */
document.addEventListener("DOMContentLoaded", () => {
    const container = document.getElementById("veiculos-destaque");
    const botaoAnterior = document.getElementById("destaques-anterior");
    const botaoProximo = document.getElementById("destaques-proximo");
    const LIMITE_VEICULOS = 6;
    if (!container) {
        return;
    }
    // =====================================================
    // FORMATAÇÃO DO PREÇO
    // =====================================================
    function formatarPreco(preco) {
        return Number(preco).toLocaleString("pt-BR", {
            style: "currency",
            currency: "BRL",
            minimumFractionDigits: 0,
            maximumFractionDigits: 0
        });
    }
    // =====================================================
    // MENSAGENS DO SISTEMA
    // =====================================================
    function exibirMensagem(mensagem) {
        const paragrafo = document.createElement("p");
        paragrafo.textContent = mensagem;
        container.replaceChildren(paragrafo);
        atualizarControles();
    }
    // =====================================================
    // CRIAÇÃO DOS CARDS DOS VEÍCULOS
    // =====================================================
    function criarCard(veiculo) {
        const card = document.createElement("article");
        card.className = "veiculo-card";

        // Container da imagem
        const imagemContainer = document.createElement("div");
        imagemContainer.className = "veiculo-imagem";


        // Imagem do veículo
        const imagem = document.createElement("img");

        imagem.src = container.dataset.imagens +
            encodeURIComponent(veiculo.imagem);
        imagem.alt = `${veiculo.marca} ${veiculo.modelo}`;
        imagem.loading = "lazy";
        imagemContainer.appendChild(imagem);
        // Informações do veículo
        const informacoes = document.createElement("div");
        informacoes.className = "veiculo-info";
        // Marca e modelo
        const titulo = document.createElement("h3");
        titulo.textContent =
            `${veiculo.marca} ${veiculo.modelo}`;
        // Ano, combustível e transmissão
        const descricao = document.createElement("p");
        descricao.textContent =
            `${veiculo.ano} • ${veiculo.combustivel} • ${veiculo.transmissao}`;
        // Preço
        const preco = document.createElement("p");
        preco.className = "veiculo-preco";
        preco.textContent = formatarPreco(veiculo.preco);
        // Botão de detalhes
        const detalhes = document.createElement("a");
        detalhes.href = container.dataset.detalhes.replace(
            /0$/,
            String(veiculo.id)
        );
        detalhes.textContent = "Ver detalhes";
        // Organização dos elementos
        informacoes.append(titulo, descricao, preco, detalhes);
        card.append(imagemContainer, informacoes);
        return card;
    }
    // =====================================================
    // CARD DE ACESSO AO CATÁLOGO COMPLETO
    // =====================================================
    function criarCardCatalogo() {
        const card = document.createElement("a");
        card.className = "veiculo-card card-catalogo-completo";
        card.href = container.dataset.catalogo;
        // Ícone
        const iconeContainer = document.createElement("div");
        iconeContainer.className = "card-catalogo-icone";
        const icone = document.createElement("i");
        icone.className = "fa-solid fa-arrow-right";
        icone.setAttribute("aria-hidden", "true");
        iconeContainer.appendChild(icone);
        // Título
        const titulo = document.createElement("h3");
        titulo.textContent = "Explore nosso catálogo";
        // Descrição
        const descricao = document.createElement("p");
        descricao.textContent = "Descubra todos os veículos disponíveis.";
        // Texto de acesso
        const texto = document.createElement("span");
        texto.className = "card-catalogo-texto";
        texto.textContent = "Ver catálogo completo";
        // Organização do card
        card.append(
            iconeContainer,
            titulo,
            descricao,
            texto
        );
        return card;
    }
    // =====================================================
    // CONTROLES DO CARROSSEL
    // ===================================================
    function atualizarControles() {
        const limite =
            container.scrollWidth - container.clientWidth;
        if (botaoAnterior) {
            botaoAnterior.disabled =
                container.scrollLeft <= 1;
        }
        if (botaoProximo) {
            botaoProximo.disabled =
                container.scrollLeft >= limite - 1;
        }
    }
    function movimentarCarrossel(direcao) {
        const card = container.querySelector(".veiculo-card");
        if (!card) {
            return;
        }
        const espacamento =
            parseFloat(getComputedStyle(container).columnGap) || 0;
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
    if (botaoAnterior) {
        botaoAnterior.addEventListener("click", () => {movimentarCarrossel(-1);});
    }
    if (botaoProximo) {
        botaoProximo.addEventListener("click", () => {movimentarCarrossel(1);});
    }
    container.addEventListener("scroll", atualizarControles);
    window.addEventListener("resize", atualizarControles);
    // =====================================================
    // CARREGAMENTO DOS VEÍCULOS PELA API
    // =====================================================
    async function carregarDestaques() {
        exibirMensagem("Carregando veículos...");
        try {
            const resposta = await fetch(container.dataset.api);
            if (!resposta.ok) {
                throw new Error("Erro ao consultar a API.");
            }
            const dados = await resposta.json();
            if (!Array.isArray(dados)) {
                throw new Error("Resposta inválida da API.");
            }
            // Seleciona somente veículos ativos
            // Prioriza os anúncios com maiores IDs
            const veiculos = dados
                .filter(veiculo => veiculo.status === "ativo")
                .sort((a, b) => Number(b.id) - Number(a.id))
                .slice(0, LIMITE_VEICULOS);
            // Verifica se existem veículos disponíveis
            if (veiculos.length === 0) {
                exibirMensagem("Nenhum veículo disponível no momento.");
                return;
            }
            // Limpa o conteúdo anterior
            container.replaceChildren();
            // Adiciona os cards dos veículos
            veiculos.forEach(veiculo => {
                container.appendChild(criarCard(veiculo));
            });
            // Adiciona o card do catálogo ao final
            container.appendChild(criarCardCatalogo());
            // Atualiza os controles
            atualizarControles();
        } catch (erro) {
            console.error("Erro ao carregar veículos:", erro);
            exibirMensagem("Não foi possível carregar os veículos.");
        }
    }
    // Inicia o carregamento
    carregarDestaques();
});
