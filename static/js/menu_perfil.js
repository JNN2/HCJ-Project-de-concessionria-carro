/* ================================== HCJ MOTORS | MENU DO PERFIL ============================================= */

document.addEventListener("DOMContentLoaded", () => {
    const menu = document.getElementById("menu-perfil");
    const botao = document.getElementById("perfil-toggle");
    const dropdown = document.getElementById("perfil-dropdown");
    if (!menu || !botao || !dropdown) {
        return;
    }
    // Alterar o estado do menu
    function alterarMenu(aberto) {
        dropdown.hidden = !aberto;
        botao.setAttribute(
            "aria-expanded",
            String(aberto)
        );
    }
    // Abrir ou fechar ao clicar no botão
    botao.addEventListener("click", () => {
        alterarMenu(dropdown.hidden);
    });
    // Fechar ao clicar fora do menu
    document.addEventListener("click", (evento) => {
        if (!menu.contains(evento.target)) {
            alterarMenu(false);
        }
    });
    // Fechar ao pressionar ESC
    document.addEventListener("keydown", (evento) => {
        if (evento.key === "Escape" && !dropdown.hidden) {
            alterarMenu(false);
            botao.focus();
        }
    });
});