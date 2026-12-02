import csv
from services.validacoes import (MARCAS, COMBUSTIVEIS, TRANSMISSOES, CARROCERIAS, CAMPOS)
from flask import current_app, jsonify, request, session
from datetime import date
from decimal import Decimal, InvalidOperation
from services.anuncios import atualizar_status_anuncio, atualizar_anuncio, buscar_anuncio
from services.imagens import validar_fotos, salvar_fotos, remover_fotos, MAX_FOTOS
import json

def validar_dados_edicao(dados):
    erros = {}

    campos_obrigatorios = [
        "marca", "modelo", "ano", "preco", "combustivel",
        "transmissao", "localizacao", "carroceria",
        "cor", "quilometragem", "descricao"
    ]

    for campo in campos_obrigatorios:
        if not dados.get(campo, "").strip():
            erros[campo] = "Este campo é obrigatório."

    opcoes = {
        "marca": MARCAS,
        "combustivel": COMBUSTIVEIS,
        "transmissao": TRANSMISSOES,
        "carroceria": CARROCERIAS
    }

    for campo, permitidas in opcoes.items():
        if dados.get(campo) not in permitidas:
            erros[campo] = "Selecione uma opção válida."

    limites = {
        "modelo": (2, 80),
        "localizacao": (3, 120),
        "cor": (2, 40),
        "descricao": (10, 500)
    }

    for campo, (minimo, maximo) in limites.items():
        valor = dados.get(campo, "").strip()
        if not minimo <= len(valor) <= maximo:
            erros[campo] = (
                f"O campo deve ter entre {minimo} e {maximo} caracteres."
            )

    if erros:
        return erros

    try:
        ano = int(dados["ano"])
        if not 1900 <= ano <= date.today().year + 1:
            erros ["ano"] = "Ano inválido"
    except ValueError:
        erros["ano"] = "Informe um ano válido"
    try:
        preco = Decimal(dados["preco"])
        if not preco.is_finite() or preco <= 0:
            erros["preco"] = "Informe um preço válido."
    except InvalidOperation:
        erros["preco"] = "Informe um preço válido."
    try:
        if int(dados["quilometragem"]) < 0:
            raise ValueError
    except ValueError:
        erros["quilometragem"] = "Quilometragem inválida."

    return erros

def alterar_status(anuncio_id):
    usuario_id = session.get("usuario_id")
    if not usuario_id:
        return jsonify(sucesso=False, mensagem="Faça login para alterar o anúncio."), 401

    dados = request.get_json(silent=True)
    status = dados.get("status") if isinstance(dados, dict) else None
    if status not in ("ativo", "pausado"):
        return jsonify(sucesso=False, mensagem="Informe um status válido."), 400

    try:
        resultado = atualizar_status_anuncio(anuncio_id, usuario_id, status)
    except (OSError, ValueError, csv.Error):
        current_app.logger.exception("Falha ao atualizar status do anúncio")
        return jsonify(sucesso=False, mensagem="Não foi possível atualizar o anúncio."), 500

    if resultado == "nao_encontrado":
        return jsonify(sucesso=False, mensagem="Anúncio não encontrado."), 404
    if resultado == "proibido":
        return jsonify(sucesso=False, mensagem="Você não pode alterar este anúncio."), 403
    return jsonify(sucesso=True, status=status), 200

def editar_anuncio(id):
    anuncio = buscar_anuncio(id)

    if anuncio is None:
        return jsonify(
            sucesso=False,
            mensagem="Anúncio não encontrado."), 404

    fotos_mantidas = request.form.get("fotos_mantidas", "[]")
    fotos_removidas = request.form.get("fotos_removidas", "[]")

    try:
        fotos_mantidas = json.loads(fotos_mantidas)
        fotos_removidas = json.loads(fotos_removidas)
    except json.JSONDecodeError:
        return jsonify(
            sucesso=False,
            mensagem="Dados das imagens inválidos."), 400

    if not isinstance(fotos_mantidas, list) or not isinstance(fotos_removidas, list):
        return jsonify(
            sucesso=False,
            mensagem="Formato das imagens inválido."), 400

    imagens_atuais = anuncio.get("imagens", "").split("|")
    imagens_atuais = [foto for foto in imagens_atuais if foto]

    if not imagens_atuais and anuncio.get("imagem"):
        imagens_atuais = [anuncio["imagem"]]

    print("FOTOS NO CSV:", imagens_atuais)
    print("FOTOS MANTIDAS:", fotos_mantidas)
    print("FOTOS REMOVIDAS:", fotos_removidas)
    if (
        not all(isinstance(foto, str) for foto in fotos_mantidas + fotos_removidas)
        or set(fotos_mantidas) & set(fotos_removidas)
        or set(fotos_mantidas + fotos_removidas) != set(imagens_atuais)
    ):
        return jsonify(
            sucesso=False,
            mensagem="A lista de imagens foi alterada ou está inválida."), 400
    novas_fotos = [
        foto for foto in request.files.getlist("novas_fotos")
        if foto and foto.filename
    ]

    if len(fotos_mantidas) + len(novas_fotos) > MAX_FOTOS:
        return jsonify(
            sucesso=False,
            mensagem=f"O anúncio pode ter no máximo {MAX_FOTOS} fotos."), 400

    erro_fotos = validar_fotos(novas_fotos)

    if erro_fotos:
        return jsonify(
            sucesso=False,
            mensagem=erro_fotos), 400

    dados = {
        campo: request.form.get(campo, "").strip()
        for campo in CAMPOS
    }

    erros = validar_dados_edicao(dados)

    if erros:
        return jsonify(
            sucesso=False,
            mensagem=next(iter(erros.values())),
            erros=erros
        ), 400

    nomes_novas = []

    try:
        # Salva as novas fotos.
        nomes_novas = salvar_fotos(novas_fotos)

        # Junta as fotos mantidas com as novas.
        fotos_finais = fotos_mantidas + nomes_novas

        # Atualiza os campos de imagens no CSV.
        dados["imagens"] = "|".join(fotos_finais)
        dados["imagem"] = fotos_finais[0] if fotos_finais else ""

        resultado = atualizar_anuncio(id, dados)

    except (OSError, ValueError, csv.Error):
        remover_fotos(nomes_novas)
        current_app.logger.exception("Falha ao atualizar anúncio")
        return jsonify(
            sucesso=False,
            mensagem="Não foi possível atualizar o anúncio."
        ), 500

    if resultado == "nao_encontrado":
        remover_fotos(nomes_novas)
        return jsonify(
            sucesso=False,
            mensagem="Anúncio não encontrado."), 404

    # Remove as fotos antigas que não foram mantidas.
    fotos_excluidas = [
        foto for foto in imagens_atuais
        if foto not in fotos_finais
    ]

    try:
        remover_fotos(fotos_excluidas)
    except OSError:
        current_app.logger.exception("Falha ao remover fotos antigas")

    return jsonify(
        sucesso=True,
        mensagem="Anúncio atualizado com sucesso!"), 200

def registrar_rotas_anuncios(app):
    app.add_url_rule(
        "/api/anuncios/<int:anuncio_id>/status",
        view_func=alterar_status,
        methods=["PATCH"],
    )

    app.add_url_rule(
        "/editar-anuncio/<int:id>",
        view_func=editar_anuncio,
        methods=["POST"],
        endpoint="atualizar_anuncio_rota"
    )
