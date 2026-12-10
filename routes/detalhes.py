import csv
from flask import abort, current_app, jsonify, render_template, session
from services.autenticacao import buscar_usuario_id
from services.veiculos import buscar_veiculo_por_id

def detalhes_veiculo(id):
    veiculo = buscar_veiculo_por_id(id)
    if veiculo is None or veiculo.get("status") == "removido":
        abort(404)
    # Permite que somente o proprietário consulte
    # os detalhes de um anúncio pausado.
    usuario_id = session.get("usuario_id")
    proprietario = (
        usuario_id is not None
        and str(usuario_id) == str(veiculo.get("usuario_id"))
    )
    if veiculo.get("status") != "ativo" and not proprietario:
        abort(404)
    return render_template(
        "detalhes_veiculo.html",
        veiculo=veiculo
    )

def contato_vendedor(id):
    if not session.get("usuario_id"):
        return jsonify(
            sucesso=False,
            mensagem="Faça login para acessar o contato.",
        ), 401
    try:
        veiculo = buscar_veiculo_por_id(id)
        if veiculo is None or veiculo.get("status") != "ativo":
            return jsonify(
                sucesso=False,
                mensagem="Anúncio ativo não encontrado.",
            ), 404
        vendedor = buscar_usuario_id(veiculo.get("usuario_id"))
    except (OSError, ValueError, KeyError, csv.Error):
        current_app.logger.exception("Falha ao consultar contato do vendedor.")
        return jsonify(
            sucesso=False,
            mensagem="Não foi possível consultar o contato.",
        ), 500

    if not vendedor or not vendedor.get("telefone"):
        return jsonify(
            sucesso=False,
            mensagem="O vendedor não possui telefone cadastrado.",
        ), 404
    return jsonify(sucesso=True, telefone=vendedor["telefone"])


def registrar_rotas_detalhes(app):
    app.add_url_rule(
        "/api/anuncios/<int:id>/contato",
        view_func=contato_vendedor,
        methods=["GET"],
    )

    app.add_url_rule(
        "/detalhes/<int:id>",
        endpoint="detalhes_veiculo",
        view_func=detalhes_veiculo,
        methods=["GET"],
    )