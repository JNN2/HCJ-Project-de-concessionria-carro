from flask import render_template, abort, session
from services.veiculos import buscar_veiculo_por_id

def detalhes_veiculo(id):
    veiculo = buscar_veiculo_por_id(id)
    if veiculo is None:
        abort(404)
    if veiculo.get("status") == "removido":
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

def registrar_rotas_detalhes(app):
    app.add_url_rule(
        "/detalhes/<int:id>",
        endpoint="detalhes_veiculo",
        view_func=detalhes_veiculo,
        methods=["GET"]
    )
