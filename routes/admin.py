import csv
from flask import render_template, current_app, jsonify
from services.sessao import admin_obrigatorio
from services.administracao import (obter_indicadores, consultar_usuarios, consultar_anuncios, remover_anuncio_irregular)

# ===================================== PAINEL ADMINISTRATIVO ===============================================
@admin_obrigatorio
def painel_admin():
    try:
        indicadores = obter_indicadores()
    except (OSError, ValueError, KeyError, csv.Error):
        current_app.logger.exception("Falha ao carregar os indicadores administrativos.")
        return render_template(
            "admin/painel.html",
            erro="Não foi possível carregar os indicadores."
        ), 500
    return render_template(
        "admin/painel.html",
        **indicadores
    )

# ============================= CONSULTA ADMINISTRATIVA DE USUÁRIOS ==================================
@admin_obrigatorio
def usuarios_admin():
    try:
        usuarios = consultar_usuarios()
    except (OSError, ValueError, KeyError, csv.Error):
        current_app.logger.exception("Falha ao consultar os usuários cadastrados.")
        return render_template(
            "admin/usuarios.html",
            usuarios=[],
            erro="Não foi possível consultar os usuários."
        ), 500
    return render_template(
        "admin/usuarios.html",
        usuarios=usuarios
    )

# ================================ CONSULTA ADMINISTRATIVA DE ANÚNCIOS =========================================
@admin_obrigatorio
def anuncios_admin():
    try:
        anuncios = consultar_anuncios()
    except (OSError, ValueError, KeyError, csv.Error):
        current_app.logger.exception("Falha ao consultar os anúncios cadastrados.")
        return render_template(
            "admin/anuncios.html",
            anuncios=[],
            erro="Não foi possível consultar os anúncios."
        ), 500
    return render_template(
        "admin/anuncios.html",
        anuncios=anuncios
    )


@admin_obrigatorio
def remover_anuncio_admin(anuncio_id):
    try:
        resultado = remover_anuncio_irregular(anuncio_id)
    except (OSError, ValueError, csv.Error):
        current_app.logger.exception("Falha ao remover anúncio irregular.")
        return jsonify(sucesso=False, mensagem="Não foi possível remover o anúncio."), 500

    if resultado == "nao_encontrado":
        return jsonify(sucesso=False, mensagem="Anúncio não encontrado."), 404
    if resultado == "ja_removido":
        return jsonify(sucesso=False, mensagem="Este anúncio já foi removido."), 409

    return jsonify(sucesso=True, status="removido", mensagem="Anúncio removido com sucesso."), 200

# ================================================ REGISTRO DAS ROTAS ADMINISTRATIVAS ==============================================
def registrar_rotas_admin(app):
    app.add_url_rule(
        "/admin",
        endpoint="painel_admin",
        view_func=painel_admin,
        methods=["GET"]
    )

    app.add_url_rule(
        "/admin/usuarios",
        endpoint="usuarios_admin",
        view_func=usuarios_admin,
        methods=["GET"]
    )

    app.add_url_rule(
        "/admin/anuncios",
        endpoint="anuncios_admin",
        view_func=anuncios_admin,
        methods=["GET"]
    )

    app.add_url_rule(
        "/admin/anuncios/<int:anuncio_id>/remover",
        endpoint="remover_anuncio_admin",
        view_func=remover_anuncio_admin,
        methods=["POST"]
    )
