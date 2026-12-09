import csv
import os
from pathlib import Path
from uuid import uuid4
from services.imagens import (validar_fotos, salvar_fotos, remover_fotos, MAX_FOTOS)

# Localização do CSV.
CAMINHO_CSV = ( Path(__file__).resolve().parent.parent/ "data" / "veiculos.csv")
# Estrutura das colunas.
COLUNAS = [
    "id",
    "marca",
    "modelo",
    "ano",
    "combustivel",
    "transmissao",
    "preco",
    "imagem",
    "imagens",
    "quilometragem",
    "carroceria",
    "cor",
    "descricao",
    "localizacao",
    "status",
    "usuario_id"
]

def ler_anuncios():
    """Realiza a leitura dos anúncios no CSV."""
    if not CAMINHO_CSV.exists():
        return []

    with CAMINHO_CSV.open("r", encoding="utf-8-sig", newline="") as arquivo:
        leitor = csv.DictReader(arquivo)
        colunas = leitor.fieldnames or []
        # Verifica a estrutura do CSV.
        if (len(colunas) != len(set(colunas)) or not set(colunas).issubset(COLUNAS) or not {"id", "status"}.issubset(colunas)):
            raise ValueError("Cabeçalho CSV incompatível.")
        registros = list(leitor)
        # Verifica registros inválidos.
        if any( None in registro or any(valor is None for valor in registro.values()) for registro in registros):
            raise ValueError("Há linhas inválidas no CSV.")
    return registros

def gravar_anuncios(registros):
    """Grava os anúncios de maneira segura no CSV."""
    CAMINHO_CSV.parent.mkdir(parents=True, exist_ok=True)

    temporario = CAMINHO_CSV.with_name(f".veiculos_{uuid4().hex}.tmp")

    try:
        with temporario.open("w", encoding="utf-8", newline="") as arquivo:
            escritor = csv.DictWriter(arquivo, fieldnames=COLUNAS)
            escritor.writeheader()
            escritor.writerows(registros)
        # Substitui o CSV somente após concluir a escrita.
        os.replace(temporario, CAMINHO_CSV)
    finally:
        temporario.unlink(missing_ok=True)

def buscar_anuncio(registros, anuncio_id):
    """Localiza um anúncio pelo ID."""
    encontrados = [
        registro for registro in registros
        if registro["id"] == str(anuncio_id)
    ]

    if len(encontrados) > 1:
        raise ValueError("Há IDs duplicados no CSV.")
    return encontrados[0] if encontrados else None


def verificar_proprietario(anuncio, usuario_id):
    """Verifica se o anúncio pertence ao usuário."""
    return (bool(usuario_id) and bool(anuncio.get("usuario_id")) and anuncio["usuario_id"] == str(usuario_id))

def salvar_anuncio(anuncio):
    """Adiciona um novo anúncio ao CSV."""
    registros = ler_anuncios()
    # Gera o próximo ID.
    novo_id = max((int(item["id"]) for item in registros),default=0) + 1

    novo = {coluna: anuncio.get(coluna, "")
        for coluna in COLUNAS
    }

    novo["id"] = novo_id
    # Converte a lista de fotos para texto.
    if isinstance(novo["imagens"], list):
        novo["imagens"] = "|".join(novo["imagens"])
    registros.append(novo)
    gravar_anuncios(registros)

    return novo_id

def atualizar_status_anuncio(anuncio_id, usuario_id, status):
    """Pausa ou reativa um anúncio."""
    registros = ler_anuncios()
    anuncio = buscar_anuncio(registros, anuncio_id)

    if anuncio is None:
        return "nao_encontrado"
    if not verificar_proprietario(anuncio, usuario_id):
        return "proibido"
    if anuncio.get("status") == "removido":
        return "proibido"
    anuncio["status"] = status
    gravar_anuncios(registros)
    return "atualizado"


def atualizar_anuncio( anuncio_id, usuario_id, dados, fotos_mantidas, arquivos):
    """Atualiza os dados de um anúncio existente."""
    registros = ler_anuncios()
    anuncio = buscar_anuncio(registros, anuncio_id)
    # Verifica a existência do anúncio.
    if anuncio is None:
        return "nao_encontrado"
    # Verifica a propriedade do anúncio.
    if not verificar_proprietario(anuncio, usuario_id):
        return "proibido"
    # Recupera as fotos atuais.
    fotos_atuais = [
        foto.strip()
        for foto in anuncio.get("imagens", "").split("|")
        if foto.strip()
    ]
    if not fotos_atuais and anuncio.get("imagem"):
        fotos_atuais = [anuncio["imagem"]]
    # Impede utilizar fotos de outros anúncios.
    if (len(fotos_mantidas) != len(set(fotos_mantidas)) or any(foto not in fotos_atuais for foto in fotos_mantidas)):
        return "fotos_invalidas"
    # Verifica a quantidade total de fotos.
    if len(fotos_mantidas) + len(arquivos) > MAX_FOTOS:
        return "limite_fotos"
    if validar_fotos(arquivos):
        return "fotos_invalidas"
    # Campos que podem ser modificados.
    campos_editaveis = ["marca", "modelo", "ano", "preco", "quilometragem", "combustivel", "transmissao", "carroceria", "cor", "localizacao", "descricao"]

    for campo in campos_editaveis:
        anuncio[campo] = dados[campo]

    novas_fotos = []

    try:
        # Reutiliza o serviço de imagens.
        novas_fotos = salvar_fotos(arquivos)
        fotos = fotos_mantidas + novas_fotos
        anuncio["imagens"] = "|".join(fotos)
        anuncio["imagem"] = fotos[0] if fotos else ""
        # Reutiliza a função de gravação.
        gravar_anuncios(registros)

    except Exception:
        remover_fotos(novas_fotos)
        raise

    return "atualizado"
