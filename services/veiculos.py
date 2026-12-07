import csv
import math
from pathlib import Path

CAMINHO_CSV = (Path(__file__).resolve().parent.parent / "data" / "veiculos.csv")

def converter_preco(preco):
    """Converte o preço do CSV para um número."""
    preco = preco.strip()
    preco = preco.replace(".", "")
    preco = preco.replace(",", ".")

    return float(preco)

def formatar_preco(preco):
    """Formata o preço no padrão brasileiro."""
    return (
        f"{float(preco):,.0f}"
        .replace(",", "X")
        .replace(".", ",")
        .replace("X", ".")
    )

def carregar_veiculos():
    """Carrega os veículos cadastrados no CSV."""
    veiculos = []
    with open( CAMINHO_CSV, "r", encoding="utf-8-sig", newline="") as arquivo:
        leitor = csv.DictReader(arquivo)
        for veiculo in leitor:
            veiculo["id"] = int(veiculo["id"])
            veiculo["preco"] = converter_preco(veiculo["preco"])
            veiculo["ano"] = int(veiculo["ano"])
            veiculo["quilometragem"] = int( veiculo["quilometragem"].replace(".", ""))
            fotos = veiculo.get("imagens", "").strip()
            veiculo["imagens"] = [
                foto.strip()
                for foto in fotos.split("|")
                if foto.strip()
            ]
            imagem = veiculo.get("imagem", "").strip()
            if not veiculo["imagens"] and imagem:
                veiculo["imagens"] = [imagem]
            veiculos.append(veiculo)
    return veiculos

def carregar_veiculos_ativos():
    """Retorna somente os anúncios ativos."""
    return [
        veiculo
        for veiculo in carregar_veiculos()
        if veiculo.get("status") == "ativo"
    ]

def obter_veiculos_destaque(limite=6):
    """Seleciona os anúncios ativos mais recentes."""
    veiculos = carregar_veiculos_ativos()
    veiculos.sort(
        key=lambda veiculo: veiculo["id"],
        reverse=True
    )
    return veiculos[:limite]

def buscar_veiculo_por_id(id):
    """Localiza um veículo pelo identificador."""
    return next(
        (
            veiculo
            for veiculo in carregar_veiculos()
            if veiculo["id"] == id
        ),
        None
    )

def obter_opcoes_filtros(veiculos):
    """Obtém as opções disponíveis para os filtros."""
    return {
        "localizacoes": sorted({
            v["localizacao"] for v in veiculos
        }),
        "marcas": sorted({
            v["marca"] for v in veiculos
        }),
        "modelos": sorted({
            v["modelo"] for v in veiculos
        })
    }

def obter_numero(filtros, campo, tipo):
    """Valida os parâmetros numéricos da pesquisa."""
    valor = filtros.get(campo, "").strip()
    if not valor:
        return None
    numero = tipo(valor)
    if not math.isfinite(numero) or numero < 0:
        raise ValueError("Filtro numérico inválido.")
    return numero

def filtrar_veiculos(veiculos, filtros):
    """Aplica os filtros informados pelo usuário."""
    termo = filtros.get("busca", "").strip().lower()
    marca = filtros.get("marca", "").strip().lower()
    modelo = filtros.get("modelo", "").strip().lower()
    localizacao = filtros.get("localizacao", "").strip().lower()
    ano_minimo = obter_numero(filtros, "ano_minimo", int)
    ano_maximo = obter_numero(filtros, "ano_maximo", int)
    km_maxima = obter_numero(filtros, "km_maxima", int)
    preco_minimo = obter_numero(
        filtros, "preco_minimo", float
    )
    preco_maximo = obter_numero(
        filtros, "preco_maximo", float
    )
    if (ano_minimo is not None and ano_maximo is not None and ano_minimo > ano_maximo):
        raise ValueError("Intervalo de anos inválido.")

    if (preco_minimo is not None and preco_maximo is not None and preco_minimo > preco_maximo):
        raise ValueError("Intervalo de preços inválido.")
    resultados = []

    for veiculo in veiculos:
        if marca and marca != veiculo["marca"].lower():
            continue
        if modelo and modelo != veiculo["modelo"].lower():
            continue
        if localizacao and localizacao != veiculo["localizacao"].lower():
            continue
        if ano_minimo is not None and veiculo["ano"] < ano_minimo:
            continue
        if ano_maximo is not None and veiculo["ano"] > ano_maximo:
            continue
        if km_maxima is not None and veiculo["quilometragem"] > km_maxima:
            continue
        if preco_minimo is not None and veiculo["preco"] < preco_minimo:
            continue
        if preco_maximo is not None and veiculo["preco"] > preco_maximo:
            continue
        if (termo in veiculo["marca"].lower() or termo in veiculo["modelo"].lower()):
            resultados.append(veiculo)

    return resultados