import csv
from services.autenticacao import CAMINHO_CSV
from services.anuncios import ler_anuncios, buscar_anuncio, gravar_anuncios
from services.veiculos import carregar_veiculos

# ==================================== CAMPOS PERMITIDOS NA CONSULTA ADMINISTRATIVA ===============================================
CAMPOS_USUARIOS_ADMIN = (
    "id_usuario",
    "nome",
    "email",
    "telefone",
    "idade",
    "perfil"
)
# ========================================== CONSULTA ADMINISTRATIVA DE USUÁRIOS =================================================
def consultar_usuarios():
    usuarios = []
    with open(CAMINHO_CSV, "r",encoding="utf-8-sig", newline="") as arquivo:
        leitor = csv.DictReader(arquivo)
        for usuario in leitor:
            if not usuario.get("id_usuario"):
                continue
            dados_usuario = {
                campo: usuario.get(campo, "")
                for campo in CAMPOS_USUARIOS_ADMIN
            }
            dados_usuario["perfil"] = (
                dados_usuario["perfil"] or "comum"
            ).strip().lower()
            usuarios.append(dados_usuario)
    return usuarios

# ============================= CONTAGEM DE USUÁRIOS ===============================================
def contar_usuarios():
    return len(consultar_usuarios())

# ==================================== INDICADORES ADMINISTRATIVOS =================================================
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
# ============================== CONSULTA ADMINISTRATIVA DE ANÚNCIOS ================================================
def consultar_anuncios():
    veiculos = carregar_veiculos()
    usuarios = consultar_usuarios()
    vendedores = {
        str(usuario["id_usuario"]).strip(): usuario["nome"]
        for usuario in usuarios
    }

    anuncios = []
    for veiculo in veiculos:
        usuario_id = str(veiculo.get("usuario_id") or "" ).strip()
        vendedor_nome = vendedores.get(usuario_id) or "Vendedor não identificado"
        anuncio = {
            "id": veiculo.get("id"),
            "marca": veiculo.get("marca"),
            "modelo": veiculo.get("modelo"),
            "ano": veiculo.get("ano"),
            "preco": veiculo.get("preco"),
            "imagem": veiculo.get("imagem"),
            "localizacao": veiculo.get("localizacao"),
            "usuario_id": usuario_id,
            "vendedor_nome": vendedor_nome,
            "status": veiculo.get("status") or "ativo"
        }
        anuncios.append(anuncio)
    return anuncios


def remover_anuncio_irregular(anuncio_id):
    """Retira um anúncio do catálogo sem apagar seu registro ou suas fotos."""
    registros = ler_anuncios()
    anuncio = buscar_anuncio(registros, anuncio_id)

    if anuncio is None:
        return "nao_encontrado"
    if anuncio.get("status") == "removido":
        return "ja_removido"

    anuncio["status"] = "removido"
    gravar_anuncios(registros)
    return "removido"
