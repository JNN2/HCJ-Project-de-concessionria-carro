import csv
from flask import (jsonify, render_template, request, session, current_app)
from services.anuncios import salvar_anuncio
from services.imagens import ( validar_fotos, salvar_fotos, remover_fotos)
from services.validacoes import (CAMPOS, validar_dados, formatar_preco_csv)

def resposta_cadastro(sucesso, mensagem, status, erros=None, anuncio_id=None):
    """Padroniza as respostas do cadastro."""
    resposta = {
        "sucesso": sucesso,
        "mensagem": mensagem
    }
    if erros is not None:
        resposta["erros"] = erros
    if anuncio_id is not None:
        resposta["anuncio_id"] = anuncio_id
    return jsonify(resposta), status


def cadastrar_veiculo():
    # GET: apresenta o formulário.
    if request.method == "GET":
        return render_template("cadastrar_veiculo.html")
    # POST: verifica a autenticação.
    usuario_id = session.get("usuario_id")
    if not usuario_id:
        return resposta_cadastro(False, "Faça login para cadastrar um anúncio.", 401 )
    # Recebe os dados do formulário.
    dados = { campo: request.form.get(campo, "").strip()
        for campo in CAMPOS
    }
    # Reutiliza as validações.
    erros = validar_dados(dados)
    if erros:
        return resposta_cadastro(False, next(iter(erros.values())), 400, erros=erros)
    # Recebe as imagens.
    arquivos = [
        arquivo
        for arquivo in request.files.getlist("fotos")
        if arquivo.filename
    ]
    erro_fotos = validar_fotos(arquivos)
    if erro_fotos:
        return resposta_cadastro(False, erro_fotos, 400, erros={"fotos": erro_fotos})
    # Prepara os dados do anúncio.
    anuncio = dados.copy()

    anuncio["preco"] = formatar_preco_csv(dados["preco"])
    anuncio["status"] = "ativo"
    anuncio["usuario_id"] = str(usuario_id)
    nomes = []
    try:
        # Salva as imagens.
        nomes = salvar_fotos(arquivos)
        anuncio["imagem"] = nomes[0] if nomes else ""
        anuncio["imagens"] = nomes
        # Persiste o anúncio.
        novo_id = salvar_anuncio(anuncio)
    except (OSError, ValueError, csv.Error):
        remover_fotos(nomes)
        current_app.logger.exception("Falha ao persistir anúncio." )
        return resposta_cadastro( False, "Não foi possível salvar o anúncio. Tente novamente.", 500)

    return resposta_cadastro(True, "Anúncio cadastrado com sucesso!", 201, anuncio_id=novo_id)

def registrar_rotas_cadastro(app):
    app.add_url_rule(
        "/cadastrar-veiculo",
        endpoint="cadastrar_veiculo",
        view_func=cadastrar_veiculo,
        methods=["GET", "POST"]
    )
