from flask import jsonify
from services.veiculos import carregar_veiculos_ativos

CAMPOS_PUBLICOS = (
    "id",
    "marca",
    "modelo",
    "ano",
    "combustivel",
    "transmissao",
    "preco",
    "imagem",
    "imagens",
    "quilometragem",
    "carroceria",
    "cor",
    "descricao",
    "localizacao",
    "status"
)

def api_veiculos():
    veiculos = carregar_veiculos_ativos()
    dados = [
        {
            campo: veiculo.get(campo)
            for campo in CAMPOS_PUBLICOS
        }
        for veiculo in veiculos
    ]
    return jsonify(dados)


def registrar_rotas_api_veiculos(app):
    app.add_url_rule(
        "/api/veiculos",
        endpoint="api_veiculos",
        view_func=api_veiculos,
        methods=["GET"]
    )
