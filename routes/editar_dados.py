import csv
import os
from flask import render_template, request, redirect, url_for, session
from werkzeug.security import check_password_hash, generate_password_hash

CAMINHO_CSV = os.path.join(
    os.path.dirname(__file__),
    "..",
    "data",
    "usuarios.csv"
)

def buscar_usuario_id(usuario_id):
    with open(CAMINHO_CSV, "r", encoding="utf-8-sig", newline="") as arquivo:
        leitor = csv.DictReader(arquivo)

        for usuario in leitor:
            if usuario["id_usuario"] == str(usuario_id):
                return usuario
    return None

def email_em_uso(email, usuario_id):
    with open(CAMINHO_CSV, "r", encoding="utf-8-sig", newline="") as arquivo:
        leitor = csv.DictReader(arquivo)

        for usuario in leitor:
            mesmo_email = usuario["email"].strip().lower() == email.strip().lower()
            outro_usuario = usuario["id_usuario"] != str(usuario_id)

            if mesmo_email and outro_usuario:
                return True

    return False

def editar_dados():
    usuario_id = session.get("usuario_id")

    if not usuario_id:
        return redirect(url_for("login"))

    usuario = buscar_usuario_id(usuario_id)

    if usuario is None:
        session.clear()
        return redirect(url_for("login"))

    email = usuario["email"]
    telefone = usuario["telefone"]

    erros = {}
    sucesso = None

    if request.method == "POST":
        email = request.form.get("email", "").strip().lower()
        telefone = request.form.get("telefone", "").strip()
        senha_atual = request.form.get("senha_atual", "").strip()
        nova_senha = request.form.get("nova_senha", "").strip()
        confirmar_senha = request.form.get("confirmar_senha", "").strip()

        if not email:
            erros["email"] = "Informe seu e-mail."
        elif "@" not in email or "." not in email.split("@")[-1]:
            erros["email"] = "Informe um e-mail válido."
        elif email_em_uso(email, usuario_id):
            erros["email"] = "Este e-mail já está cadastrado."

        telefone_numeros = "".join(
            caractere for caractere in telefone if caractere.isdigit())

        if not telefone:
            erros["telefone"] = "Informe seu telefone."
        elif len(telefone_numeros) not in (10, 11):
            erros["telefone"] = "Informe um telefone válido."

            
        if senha_atual or nova_senha or confirmar_senha:
            if not senha_atual:
                erros["senha_atual"] = "Informe sua senha atual."

            elif not check_password_hash(usuario["senha"], senha_atual):
                erros["senha_atual"] = "A senha atual está incorreta."

            if not nova_senha:
                erros["nova_senha"] = "Informe a nova senha."

            elif len(nova_senha) < 8:
                erros["nova_senha"] = "A nova senha deve ter pelo menos 8 caracteres."

            if not confirmar_senha:
                erros["confirmar_senha"] = "Confirme sua nova senha."

            elif nova_senha != confirmar_senha:
                erros["confirmar_senha"] = "As senhas não coincidem."

        if not erros:
            usuarios = []

            with open(CAMINHO_CSV, "r", encoding="utf-8-sig", newline="") as arquivo:
                leitor = csv.DictReader(arquivo)
                campos = leitor.fieldnames

                for usuario_csv in leitor:
                    if usuario_csv["id_usuario"] == str(usuario_id):
                        usuario_csv["email"] = email
                        usuario_csv["telefone"] = telefone

                        if nova_senha:
                            usuario_csv["senha"] = generate_password_hash(nova_senha)

                    usuarios.append(usuario_csv)

            with open(CAMINHO_CSV, "w", encoding="utf-8", newline="") as arquivo:
                escritor = csv.DictWriter(arquivo, fieldnames=campos)
                escritor.writeheader()
                escritor.writerows(usuarios)

            session["usuario_email"] = email
            sucesso = "Dados atualizados com sucesso!"

    return render_template(
        "editar_dados.html",
        email=email,
        telefone=telefone,
        erros=erros,
        sucesso=sucesso)                                                       

def registrar_rotas_editar_dados(app):
    app.add_url_rule(
        "/editar-dados",
        endpoint="editar_dados",
        view_func=editar_dados,
        methods=["GET", "POST"]
    )