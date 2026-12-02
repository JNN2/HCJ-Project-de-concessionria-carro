from flask import render_template, session, redirect

def meus_anuncios(carregar_veiculos):
    # Recupera o ID do usuário autenticado.
    usuario_id = session.get("usuario_id")
    # Impede o acesso de usuários não autenticados.
    if not usuario_id:
        return redirect("/login")
    # Carrega os veículos cadastrados no CSV.
    veiculos = carregar_veiculos()
    # Lista que armazenará os anúncios do vendedor.
    anuncios = []
    # Percorre todos os veículos cadastrados.
    for veiculo in veiculos:
        # Verifica se o anúncio pertence ao usuário logado.
        if str(veiculo.get("usuario_id", "")) == str(usuario_id):
            anuncios.append(veiculo)
    # Envia somente os anúncios do vendedor ao HTML.
    return render_template("meus_anuncios.html", anuncios=anuncios )

def registrar_rotas_meus_anuncios(app, carregar_veiculos):
    # Registra a rota na aplicação Flask.
    app.add_url_rule(
        "/meus-anuncios",
        endpoint="meus_anuncios",
        view_func=lambda: meus_anuncios(carregar_veiculos),
        methods=["GET"]
    )
