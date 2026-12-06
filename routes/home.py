from flask import render_template
from services.veiculos import obter_veiculos_destaque

def home():
    veiculos = obter_veiculos_destaque()
    return render_template(
        "home.html",
        veiculos=veiculos
    )

def registrar_rotas_home(app):
    app.add_url_rule(
        "/",
        endpoint="home",
        view_func=home,
        methods=["GET"]
    )
