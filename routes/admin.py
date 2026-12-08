import csv
from flask import render_template, current_app
from services.sessao import admin_obrigatorio
from services.administracao import (obter_indicadores, consultar_usuarios, consultar_anuncios)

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