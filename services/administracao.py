import csv
from services.autenticacao import CAMINHO_CSV
from services.veiculos import carregar_veiculos

# =====================================================
# CONTAGEM DE USUÁRIOS
# =====================================================
def contar_usuarios():
    with open(CAMINHO_CSV, "r", encoding="utf-8-sig", newline="") as arquivo:
        leitor = csv.DictReader(arquivo)
        return sum(
            1
            for usuario in leitor
            if usuario.get("id_usuario")
        )
# =====================================================
# INDICADORES ADMINISTRATIVOS
# =====================================================
def obter_indicadores():
    veiculos = carregar_veiculos()
    anuncios_ativos = sum(
        1
        for veiculo in veiculos
        if veiculo.get("status") == "ativo"
    )
    anuncios_pausados = sum(
        1
        for veiculo in veiculos
        if veiculo.get("status") == "pausado"
    )
    return {
        "total_usuarios": contar_usuarios(),
        "total_anuncios": len(veiculos),
        "anuncios_ativos": anuncios_ativos,
        "anuncios_pausados": anuncios_pausados
    }
