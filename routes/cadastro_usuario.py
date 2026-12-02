from flask import render_template, request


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
        email = request.form.get("email", "").strip()
        senha = request.form.get("senha", "").strip()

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
        else:
            sucesso = "Cadastro realizado com sucesso!"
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