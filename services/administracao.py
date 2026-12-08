import csv
from services.autenticacao import CAMINHO_CSV
from services.veiculos import carregar_veiculos

# ======================== CONSULTA ADMINISTRATIVA DE USUÁRIOS ==================
def consultar_usuarios():
    usuarios = []
    with open(CAMINHO_CSV, "r", encoding="utf-8-sig", newline="") as arquivo:
        leitor = csv.DictReader(arquivo)
        for usuario in leitor:
            if not usuario.get("id_usuario"):
                continue

            usuarios.append({
                "id_usuario": usuario["id_usuario"],
                "nome": usuario["nome"],
                "email": usuario["email"],
                "telefone": usuario["telefone"],
                "idade": usuario["idade"],
                "perfil": (
                    usuario.get("perfil") or "comum"
                ).strip().lower()
            })
    return usuarios

# ============================ CONTAGEM DE USUÁRIOS =========================================
def contar_usuarios():
    return len(consultar_usuarios())

# ========================  INDICADORES ADMINISTRATIVOS =============================================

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
