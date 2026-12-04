from flask import render_template, request, redirect, url_for, session

def registrar_rotas_login(app):
    @app.route("/login", methods=["GET", "POST"])
    def login():
        # Redireciona usuários já autenticados
        if session.get("usuario_id"):
            return redirect(url_for("home"))
        # Autenticação será implementada na tarefa de backend
        if request.method == "POST":
            email = request.form.get("email", "").strip()
            return render_template(
                "login.html",
                email=email,
                erro="A autenticação ainda não está disponível."
            ), 501
        # Exibe a página de login
        return render_template("login.html")
