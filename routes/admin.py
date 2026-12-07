import csv
from flask import (render_template, current_app)
from services.sessao import admin_obrigatorio
from services.administracao import obter_indicadores
# =====================================================
# PAINEL ADMINISTRATIVO
# =====================================================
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
# =====================================================
# REGISTRO DAS ROTAS
# =====================================================
def registrar_rotas_admin(app):
    app.add_url_rule(
        "/admin",
        endpoint="painel_admin",
        view_func=painel_admin,
        methods=["GET"]
    )