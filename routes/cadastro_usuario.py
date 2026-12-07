from flask import ( render_template, request, redirect, url_for, flash, session)
import csv
import os
from werkzeug.security import generate_password_hash

def id_usuario():

    caminho = os.path.join(
        os.path.dirname(__file__),
        "..",
        "data",
        "usuarios.csv"
    )

    with open(caminho, "r", encoding="utf-8", newline="") as arquivo:

        leitor = csv.DictReader(arquivo)

        ids = [
            int(usuario["id_usuario"])
            for usuario in leitor
            if usuario["id_usuario"].isdigit()
        ]

    return max(ids, default=0) + 1

def cadastrar_usuario():
    erro = None
    sucesso = None

    nome = ""
    telefone = ""
    idade = ""
    email = ""

    if request.method == "POST":
        nome = request.form.get("nome", "").strip()
        telefone = request.form.get("telefone", "").strip()
        idade = request.form.get("idade", "").strip()
        email = request.form.get("email", "").strip().lower()
        senha = request.form.get("senha", "").strip()

        # Validação dos dados
        if not nome or not telefone or not idade or not email or not senha:
            erro = "Preencha todos os campos."

        elif len(nome.split()) < 2:
            erro = "Informe seu nome completo."

        elif not telefone.replace("(", "").replace(")", "").replace("-", "").replace(" ", "").isdigit() or len(telefone.replace("(", "").replace(")", "").replace("-", "").replace(" ", "")) not in (10, 11):
            erro = "Informe um telefone válido."

        elif not idade.isdigit() or not 1 <= int(idade) <= 120:
            erro = "Informe uma idade válida."

        elif "@" not in email or "." not in email:
            erro = "Informe um e-mail válido."

        elif len(senha) < 8:
            erro = "A senha deve ter pelo menos 8 caracteres."

        elif email_existente(email):
            erro = "Este e-mail já está cadastrado."

        else:
            caminho = os.path.join(os.path.dirname(__file__), "..", "data", "usuarios.csv")
            # Gera o identificador do novo usuário
            novo_id = id_usuario()
            # Salva o usuário no CSV
            with open(caminho, "a", encoding="utf-8", newline="") as arquivo:
                escritor = csv.writer(arquivo)
                escritor.writerow([
                    novo_id,
                    nome,
                    telefone,
                    idade,
                    email,
                    generate_password_hash(senha),
                    "comum"
                ])
            # Limpa os dados anteriores da sessão
            session.clear()
            # Autentica automaticamente o usuário
            session["usuario_id"] = novo_id
            session["usuario_nome"] = nome
            session["usuario_email"] = email

            flash("Cadastro realizado com sucesso!", "success")
            # Redireciona para a homepage autenticada
            return redirect(url_for("home"))

    return render_template(
        "cadastrar_usuario.html",
        erro=erro,
        sucesso=sucesso,
        nome=nome,
        telefone=telefone,
        idade=idade,
        email=email
    )
def registrar_rotas_cadastro_usuario(app):
    app.add_url_rule(
        "/cadastrar-usuario",
        endpoint="cadastrar_usuario",
        view_func=cadastrar_usuario,
        methods=["GET", "POST"]
    )

def email_existente(email):
    caminho = os.path.join(os.path.dirname(__file__), "..", "data", "usuarios.csv")

    with open(caminho, "r", encoding="utf-8", newline="") as arquivo:
        leitor = csv.DictReader(arquivo)

        for usuario in leitor:
            if usuario["email"].strip().lower() == email.strip().lower():
                return True

    return False