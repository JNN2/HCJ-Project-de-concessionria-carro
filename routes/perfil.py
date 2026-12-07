from flask import abort, render_template, session
from services.autenticacao import buscar_usuario_por_email
from services.sessao import login_obrigatorio


@login_obrigatorio
def perfil():
    usuario = buscar_usuario_por_email(session["usuario_email"])
    if usuario is None:
        abort(404)

    return render_template(
        "perfil.html",
        telefone=usuario["telefone"],
        idade=usuario["idade"]
    )


def registrar_rotas_perfil(app):
    app.add_url_rule(
        "/perfil",
        endpoint="perfil",
        view_func=perfil,
        methods=["GET"]
    )
