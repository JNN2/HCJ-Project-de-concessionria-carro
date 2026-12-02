// Aguarda o carregamento da página.
document.addEventListener("DOMContentLoaded", () => {
    const botao = document.querySelector("#btn-contato-vendedor");
    const mensagem = document.querySelector("#contato-mensagem");
    // Verifica se o componente existe na página.
    if (!botao || !mensagem) return;
    // Exibe mensagens de retorno ao usuário.
    function exibirMensagem(texto) {
        mensagem.textContent = texto;
    }
    // Redireciona o usuário para a página de login.
    function redirecionarLogin() {
        exibirMensagem("Você precisa estar autenticado para entrar em contato.");
        setTimeout(() => {window.location.href = "/login";}, 1500);
    }

    // Abre o WhatsApp com uma mensagem personalizada.
    function abrirWhatsApp(telefone) {
        // Remove espaços, parênteses e outros caracteres.
        let numero = String(telefone || "").replace(/\D/g, "");
        // Adiciona o código do Brasil, quando necessário.
        if (numero.length === 10 || numero.length === 11) {
            numero = "55" + numero;
        }
        // Verifica se o telefone possui um formato válido.
        if (!/^55\d{10,11}$/.test(numero)) {
            exibirMensagem( "O vendedor não possui um telefone válido.");
            return false;
        }

        // Recupera as informações do veículo.
        const marca = botao.dataset.marca;
        const modelo = botao.dataset.modelo;
        const ano = botao.dataset.ano;
        // Monta a mensagem personalizada.
        const texto = `Olá! Encontrei seu ${marca} ${modelo} ${ano} ` +
            `no HCJ Motors e gostaria de obter mais informações. ` +
            `O veículo ainda está disponível?`;

        // Monta o endereço do WhatsApp.
        const link = `https://wa.me/${numero}?text=${encodeURIComponent(texto)}`;
        // Redireciona para o WhatsApp.
        window.location.href = link;
        return true;
    }
    // Evento de clique no botão de contato.
    botao.addEventListener("click", async () => {
        const id = botao.dataset.id;
        const conteudoOriginal = botao.innerHTML;
        let redirecionando = false;
        // Limpa mensagens anteriores.
        mensagem.textContent = "";
        // Impede cliques duplicados.
        botao.disabled = true;
        botao.textContent = "Verificando contato...";

        try {
            // Consulta a rota Flask da Task #70.
            // ATENÇÃO: endereço provisório.
            const resposta = await fetch(
                `/api/anuncios/${encodeURIComponent(id)}/contato`,
                {
                    method: "GET",
                    credentials: "same-origin",
                    headers: {
                        "Accept": "application/json"
                    }
                }
            );
            // Usuário não autenticado.
            if (resposta.status === 401) {
                redirecionando = true;
                redirecionarLogin();
                return;
            }

            // Usuário sem autorização.
            if (resposta.status === 403) {
                exibirMensagem("Você não possui autorização para acessar este contato.");
                return;
            }

            // Verifica se o servidor retornou JSON.
            const tipo = resposta.headers.get("content-type") || "";
            if (!tipo.includes("application/json")) {
                exibirMensagem("Não foi possível consultar o contato do vendedor." );
                return;
            }
            const dados = await resposta.json();

            // Verifica erros retornados pelo backend.
            if (!resposta.ok || dados.sucesso === false) {
                exibirMensagem(dados.mensagem || "Não foi possível acessar o contato do vendedor.");
                return;
            }

            // Verifica se o vendedor possui telefone.
            if (!dados.telefone) {
                exibirMensagem( "O vendedor não possui informações de contato disponíveis.");
                return;
            }

            // Abre o WhatsApp.
            redirecionando = abrirWhatsApp(dados.telefone);
        } catch (erro) {
            console.error("Erro ao consultar contato:", erro);
            exibirMensagem("Erro de comunicação com o servidor. Tente novamente.");
        } finally {
            // Restaura o botão caso não ocorra redirecionamento.
            if (!redirecionando) {
                botao.disabled = false;
                botao.innerHTML = conteudoOriginal;
            }
        }
    });
});
