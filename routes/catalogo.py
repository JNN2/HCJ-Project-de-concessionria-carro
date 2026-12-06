from flask import render_template, request, abort
from services.veiculos import (carregar_veiculos_ativos, obter_opcoes_filtros, filtrar_veiculos)

def catalogo():
    veiculos = carregar_veiculos_ativos()
    opcoes = obter_opcoes_filtros(veiculos)
    return render_template(
        "catalogo.html",
        veiculos=veiculos,
        **opcoes
    )

def resultados_pesquisa():
    veiculos = carregar_veiculos_ativos()
    opcoes = obter_opcoes_filtros(veiculos)
    try:
        resultados = filtrar_veiculos(
            veiculos,
            request.args
        )
    except ValueError:
        abort(400, description="Filtros de pesquisa inválidos.")
        
    return render_template(
        "catalogo.html",
        veiculos=resultados,
        **opcoes
    )

def registrar_rotas_catalogo(app):
    app.add_url_rule(
        "/catalogo",
        endpoint="catalogo",
        view_func=catalogo,
        methods=["GET"]
    )
    app.add_url_rule(
        "/resultados-pesquisa",
        endpoint="resultados_pesquisa",
        view_func=resultados_pesquisa,
        methods=["GET"]
    )
