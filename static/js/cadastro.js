/* =====================================================
   HCJ MOTORS | CADASTRO DE VEÍCULOS
   ===================================================== */
document.addEventListener("DOMContentLoaded", () => {
    const form = document.querySelector(".cadastro-form");
    if (!form) return;
    const descricao = form.querySelector("#descricao");
    const fotos = form.querySelector("#fotos");
    const botaoEnviar = form.querySelector(".cadastro-btn-enviar");

    // ELEMENTOS DE FEEDBACK
    const mensagem = document.createElement("div");
    mensagem.className = "cadastro-mensagem";
    mensagem.setAttribute("role", "status");
    mensagem.setAttribute("aria-live", "polite");
    mensagem.hidden = true;
    form.prepend(mensagem);
    const contador = document.createElement("small");
    contador.className = "cadastro-contador";
    descricao.closest(".cadastro-campo").append(contador);
    const previa = document.createElement("div");
    previa.className = "cadastro-previas";
    form.querySelector(".cadastro-fotos").append(previa);
    const resumoFotos = document.createElement("small");
    resumoFotos.className = "cadastro-resumo-fotos";
    form.querySelector(".cadastro-fotos").append(resumoFotos);

    // MENSAGENS DO SISTEMA
    function mostrarMensagem(texto, tipo = "erro") {
        mensagem.textContent = texto;
        mensagem.className =
            `cadastro-mensagem cadastro-mensagem--${tipo}`;
        mensagem.hidden = false;
    }
    function limparMensagem() {
        mensagem.textContent = "";
        mensagem.hidden = true;
    }
    // ERROS RETORNADOS PELO BACKEND
    function limparErros() {
        form.querySelectorAll(".cadastro-erro").forEach(erro => {
            erro.remove();
        });
        form.querySelectorAll("[aria-invalid]").forEach(campo => {
            campo.removeAttribute("aria-invalid");
        });
    }
    function mostrarErros(erros) {
        Object.entries(erros || {}).forEach(([nome, texto]) => {
            const campo = form.elements.namedItem(nome);
            if (!campo) return;
            const grupo = campo.closest(".cadastro-campo")
                || campo.closest(".cadastro-fotos");
            if (!grupo) return;
            campo.setAttribute("aria-invalid", "true");
            const erro = document.createElement("small");
            erro.className = "cadastro-erro";
            erro.setAttribute("role", "alert");
            erro.textContent = texto;
            grupo.append(erro);
        });
    }
    // CONTADOR DE CARACTERES
    function atualizarContador() {
        const limite = descricao.maxLength > 0
            ? descricao.maxLength
            : 500;
        contador.textContent =
            `${descricao.value.length}/${limite} caracteres`;
    }
    descricao.addEventListener(
        "input",
        atualizarContador
    );
    // PRÉ-VISUALIZAÇÃO DAS FOTOS
    let urlsTemporarias = [];
    function limparPrevias() {
        urlsTemporarias.forEach(url => {
            URL.revokeObjectURL(url);
        });
        urlsTemporarias = [];
        previa.replaceChildren();
        resumoFotos.textContent = "";
    }

    function atualizarPrevias() {
        limparPrevias();
        const arquivos = Array.from(fotos.files);
        resumoFotos.textContent =
            `${arquivos.length} foto(s) selecionada(s).`;

        arquivos.forEach(arquivo => {
            if (!arquivo.type.startsWith("image/")) return;
            const url = URL.createObjectURL(arquivo);
            urlsTemporarias.push(url);
            const imagem = document.createElement("img");
            imagem.src = url;
            imagem.alt = `Prévia de ${arquivo.name}`;
            const item = document.createElement("div");
            item.className = "cadastro-previa-item";
            item.append(imagem);
            previa.append(item);
        });
    }
    fotos.addEventListener(
        "change",
        atualizarPrevias
    );
    // LIMPEZA DO FORMULÁRIO
    form.addEventListener("reset", () => {
        limparMensagem();
        limparErros();
        limparPrevias();
        queueMicrotask(atualizarContador);
    });
    // ENVIO DO FORMULÁRIO
    form.addEventListener("submit", async (evento) => {
        evento.preventDefault();
        limparMensagem();
        limparErros();
        const dados = new FormData(form);
        const textoOriginal = botaoEnviar.innerHTML;
        botaoEnviar.disabled = true;
        botaoEnviar.textContent = "Enviando...";

        try {
            const resposta = await fetch(form.action, {
                method: "POST",
                body: dados,
                credentials: "same-origin",
                headers: {
                    "Accept": "application/json"
                }
            });
            const resultado = await resposta.json();
            if (resposta.status === 401) {
                window.location.href = "/login";
                return;
            }

            if (!resposta.ok || !resultado.sucesso) {
                mostrarErros(resultado.erros);
                mostrarMensagem(
                    resultado.mensagem ||
                    "Não foi possível cadastrar o anúncio."
                );
                return;
            }
            form.reset();
            mostrarMensagem(
                resultado.mensagem,
                "sucesso"
            );
        } catch (erro) {
            mostrarMensagem("Não foi possível comunicar com o servidor.");
        } finally {
            botaoEnviar.disabled = false;
            botaoEnviar.innerHTML = textoOriginal;
        }
    });
    atualizarContador();
});
