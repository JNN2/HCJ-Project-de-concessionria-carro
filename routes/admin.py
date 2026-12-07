from flask import render_template
from services.sessao import login_obrigatorio

@login_obrigatorio
def painel_admin():
    return render_template("admin/painel.html")

def registrar_rotas_admin(app):
    app.add_url_rule(
        "/admin",
        endpoint="painel_admin",
        view_func=painel_admin,
        methods=["GET"]
    )