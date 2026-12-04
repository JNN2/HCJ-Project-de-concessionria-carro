/*
 * HCJ Motors — Tela de login
 * Task #101 — Criar tela de login
 */
document.addEventListener("DOMContentLoaded", () => {
    const senha = document.getElementById("senha");
    const botao = document.getElementById("alternar-senha");
    if (!senha || !botao) {
        return;
    }
    const icone = botao.querySelector("i");

    // Mostrar ou ocultar a senha
    botao.addEventListener("click", () => {
        const senhaOculta = senha.type === "password";
        senha.type = senhaOculta ? "text" : "password";
        icone.classList.toggle("fa-eye", !senhaOculta);
        icone.classList.toggle("fa-eye-slash", senhaOculta);
        botao.setAttribute(
            "aria-label",
            senhaOculta ? "Ocultar senha" : "Mostrar senha"
        );
        botao.setAttribute(
            "aria-pressed",
            String(senhaOculta)
        );
    });

});
