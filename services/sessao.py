import csv
from functools import wraps
from flask import (session, request, redirect, url_for, jsonify, abort, current_app, g)
from services.autenticacao import CAMINHO_CSV
# =====================================================
# VERIFICAÇÃO DE AUTENTICAÇÃO
# =====================================================
def login_obrigatorio(funcao):
    @wraps(funcao)
    def verificar_sessao(*args, **kwargs):
        if not session.get("usuario_id"):
            if request.method == "GET":
                return redirect(url_for("login"))
            return jsonify(
                sucesso=False,
                mensagem="Faça login para acessar esta funcionalidade."
            ), 401
        return funcao(*args, **kwargs)
    return verificar_sessao

# =====================================================
# VERIFICAÇÃO DO PERFIL ADMINISTRATIVO
# =====================================================
def administrador_autorizado():
    if "administrador_autorizado" in g:
        return g.administrador_autorizado
    g.administrador_autorizado = False
    usuario_id = session.get("usuario_id")

    if not usuario_id:
        return False
    try:
        with open(CAMINHO_CSV, "r", encoding="utf-8-sig", newline="") as arquivo:
            leitor = csv.DictReader(arquivo)
            for usuario in leitor:
                if usuario.get("id_usuario") == str(usuario_id):
                    perfil = usuario.get("perfil") or "comum"
                    g.administrador_autorizado = (
                        perfil.strip().lower() == "admin"
                    )
                    break
    except (OSError, csv.Error):
        current_app.logger.exception("Falha ao verificar o perfil administrativo.")
    return g.administrador_autorizado

# =====================================================
# PROTEÇÃO DAS ROTAS ADMINISTRATIVAS
# =====================================================
def admin_obrigatorio(funcao):
    @wraps(funcao)
    @login_obrigatorio
    def verificar_administrador(*args, **kwargs):
        if not administrador_autorizado():
            if request.method == "GET":
                abort(403)
            return jsonify(
                sucesso=False,
                mensagem="Você não possui permissão administrativa."
            ), 403
        return funcao(*args, **kwargs)
    return verificar_administrador