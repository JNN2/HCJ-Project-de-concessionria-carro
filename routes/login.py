from flask import (render_template, request, redirect,url_for, session, current_app)
from services.autenticacao import verificar_credenciais

def registrar_rotas_login(app):
    @app.route("/login", methods=["GET", "POST"])
    def login():
        # Impede que usuários autenticados acessem o login
        if session.get("usuario_id"):
            return redirect(url_for("home"))
        erro = None
        email = ""

        if request.method == "POST":
            # Recebe os dados do formulário
            email = request.form.get("email", "").strip().lower()
            senha = request.form.get("senha", "").strip()
            # Verifica os campos obrigatórios
            if not email or not senha:
                erro = "Preencha todos os campos."

                return render_template(
                    "login.html",
                    email=email,
                    erro=erro
                ), 400
            try:
                # Verifica as credenciais do usuário
                usuario = verificar_credenciais(email, senha)

            except (OSError, ValueError, KeyError) as erro_csv:
                current_app.logger.error(
                    "Erro ao consultar usuários: %s",
                    erro_csv
                )

                return render_template(
                    "login.html",
                    email=email,
                    erro="Não foi possível realizar o login."
                ), 500

            # Credenciais inválidas
            if usuario is None:
                erro = "E-mail ou senha inválidos."

                return render_template(
                    "login.html",
                    email=email,
                    erro=erro
                ), 401

            # Limpa os dados anteriores da sessão
            session.clear()

            # Inicia a sessão do usuário
            session["usuario_id"] = usuario["id_usuario"]
            session["usuario_nome"] = usuario["nome"]
            session["usuario_email"] = usuario["email"]

            # Redireciona para a homepage
            return redirect(url_for("home"))
        
        # Exibe a tela de login
        return render_template(
            "login.html",
            email=email,
            erro=erro
        )
