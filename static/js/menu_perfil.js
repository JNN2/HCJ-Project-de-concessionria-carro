/* =================================HCJ MOTORS | MENU DO PERFIL======================================== */
document.addEventListener("DOMContentLoaded", () => {
    const menu = document.getElementById("menu-perfil");
    const botao = document.getElementById("perfil-toggle");
    const dropdown = document.getElementById("perfil-dropdown");
    if (!menu || !botao || !dropdown) {
        return;
    }

    // Abrir menu
    function abrirMenu() {
        dropdown.hidden = false;
        botao.setAttribute("aria-expanded", "true");
    }

    // Fechar menu
    function fecharMenu() {
        dropdown.hidden = true;
        botao.setAttribute("aria-expanded", "false");
    }

    // Alternar abertura do menu
    botao.addEventListener("click", () => {
        if (dropdown.hidden) {
            abrirMenu();
        } else {
            fecharMenu();
        }
    });

    // Fechar ao clicar fora do menu
    document.addEventListener("click", (evento) => {
        if (!menu.contains(evento.target)) {
            fecharMenu();
        }
    });

    // Fechar ao pressionar ESC
    document.addEventListener("keydown", (evento) => {
        if (evento.key === "Escape" && !dropdown.hidden) {
            fecharMenu();
            botao.focus();
        }
    });
});