import csv
import json
from flask import (render_template, request, session, jsonify, redirect, abort, current_app)
from services.validacoes import ( CAMPOS, validar_dados, formatar_preco_csv)
from services.anuncios import (atualizar_anuncio, verificar_proprietario)


def editar_anuncio(id, carregar_veiculos):
    # Verifica a autenticação.
    usuario_id = session.get("usuario_id")
    if not usuario_id:
        if request.method == "GET":
            return redirect("/login")
        return jsonify(sucesso=False, mensagem="Faça login para editar o anúncio."), 401
    # GET: carrega o formulário de edição.
    if request.method == "GET":
        try:
            veiculos = carregar_veiculos()
        except (OSError, ValueError, csv.Error):
            current_app.logger.exception("Falha ao consultar anúncio.")
            abort(500)
        veiculo = next((v for v in veiculos if v["id"] == id),None)

        if veiculo is None:
            abort(404)
        # Verifica se o anúncio pertence ao vendedor.
        if not verificar_proprietario(veiculo, usuario_id):
            abort(403)
        return render_template("editar_anuncio.html", veiculo=veiculo)
    # POST: recebe os dados atualizados.
    dados = {campo: request.form.get(campo, "").strip()
        for campo in CAMPOS
    }
    # Reutiliza as validações do cadastro.
    erros = validar_dados(dados)
    if erros:
        return jsonify(sucesso=False, mensagem=next(iter(erros.values())), erros=erros), 400
    # Formata o preço para o CSV.
    dados["preco"] = formatar_preco_csv(dados["preco"])
    # Recupera as fotos mantidas pelo usuário.
    try:
        fotos_mantidas = json.loads(request.form.get("fotos_mantidas", ""))
        if not isinstance(fotos_mantidas, list):
            raise ValueError
        if not all( isinstance(foto, str) for foto in fotos_mantidas):
            raise ValueError

    except (ValueError, TypeError):
        return jsonify(sucesso=False, mensagem="Lista de fotos inválida."), 400
    # Recupera as novas imagens.
    arquivos = [
        arquivo
        for arquivo in request.files.getlist("novas_fotos")
        if arquivo.filename
    ]

    # Solicita a atualização ao service.
    try:
        resultado = atualizar_anuncio(
            id,
            usuario_id,
            dados,
            fotos_mantidas,
            arquivos
        )

    except (OSError, ValueError, csv.Error):
        current_app.logger.exception("Falha ao atualizar anúncio.")

        return jsonify(sucesso=False, mensagem="Não foi possível atualizar o anúncio."), 500

    # Trata os possíveis erros.
    erros = {
        "nao_encontrado": ("Anúncio não encontrado.", 404),
        "proibido": ("Você não possui autorização para editar este anúncio.",403),
        "fotos_invalidas": ("As imagens informadas são inválidas.", 400),
        "limite_fotos": ("O anúncio pode possuir até 8 fotos.", 400)
    }
    if resultado in erros:
        mensagem, status = erros[resultado]
        return jsonify(sucesso=False, mensagem=mensagem), status
    
    return jsonify(sucesso=True,mensagem="Anúncio atualizado com sucesso!"), 200

def registrar_rotas_editar_anuncio(app, carregar_veiculos):
    app.add_url_rule(
        "/editar-anuncio/<int:id>",
        endpoint="editar_anuncio",
        view_func=lambda id: editar_anuncio( id, carregar_veiculos),
        methods=["GET", "POST"]
    )
