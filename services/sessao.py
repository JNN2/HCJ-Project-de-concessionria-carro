from functools import wraps
from flask import (session, request, redirect, url_for, jsonify)

def login_obrigatorio(funcao):
    @wraps(funcao)
    def verificar_sessao(*args, **kwargs):
        # Verifica se o usuário está autenticado
        if not session.get("usuario_id"):
            # Requisições de páginas HTML
            if request.method == "GET":
                return redirect(url_for("login"))
            # Requisições de alteração de dados
            return jsonify(
                sucesso=False,
                mensagem="Faça login para acessar esta funcionalidade."
            ), 401
        # Permite o acesso à funcionalidade
        return funcao(*args, **kwargs)
    return verificar_sessao
