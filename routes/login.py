from flask import (render_template, request, redirect, url_for, session, current_app)
from services.autenticacao import verificar_credenciais

def registrar_rotas_login(app):
    # LOGIN DE USUÁRIO
    @app.route("/login", methods=["GET", "POST"])
    def login():
        # Impede o acesso de usuários autenticados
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
                # Verifica as credenciais
                usuario = verificar_credenciais(email, senha)
            except (OSError, ValueError, KeyError) as erro_csv:
                current_app.logger.error("Erro ao consultar usuários: %s", erro_csv)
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
            # Inicia a sessão
            session["usuario_id"] = usuario["id_usuario"]
            session["usuario_nome"] = usuario["nome"]
            session["usuario_email"] = usuario["email"]

            return redirect(url_for("home"))
        
        return render_template(
            "login.html",
            email=email,
            erro=erro
        )
    # LOGOUT DE USUÁRIO
    @app.route("/logout", methods=["POST"])
    def logout():
        # Encerra a sessão do usuário
        session.clear()
        # Redireciona para a homepage
        return redirect(url_for("home"))
