from flask import render_template, session
from services.sessao import login_obrigatorio

@login_obrigatorio
def meus_anuncios(carregar_veiculos):
    # Recupera o usuário autenticado
    usuario_id = session.get("usuario_id")
    # Carrega os veículos cadastrados
    veiculos = carregar_veiculos()
    # Lista de anúncios do usuário
    anuncios = []

    for veiculo in veiculos:
        # Verifica se o anúncio pertence ao usuário
        if str(veiculo.get("usuario_id", "")) == str(usuario_id):
            anuncios.append(veiculo)

    return render_template(
        "meus_anuncios.html",
        anuncios=anuncios
    )

def registrar_rotas_meus_anuncios(app, carregar_veiculos):

    app.add_url_rule(
        "/meus-anuncios",
        endpoint="meus_anuncios",
        view_func=lambda: meus_anuncios(carregar_veiculos),
        methods=["GET"]
    )
