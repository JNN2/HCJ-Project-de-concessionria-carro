from flask import (Flask, abort, jsonify, redirect, render_template, request, session, url_for)
from routes.cadastro import registrar_rotas_cadastro
from routes.anuncios import registrar_rotas_anuncios
from routes.cadastro_usuario import registrar_rotas_cadastro_usuario
from routes.meus_anuncios import registrar_rotas_meus_anuncios
from routes.editar_anuncio import registrar_rotas_editar_anuncio
from routes.login import registrar_rotas_login
import os
import csv

app = Flask(__name__)
# Configure FLASK_SECRET_KEY no ambiente em produção.
app.config["SECRET_KEY"] = os.environ.get(
    "FLASK_SECRET_KEY",
    "chave-apenas-para-desenvolvimento-local"
)


def converter_preco(preco):
    preco = preco.strip()
    preco = preco.replace(".", "")
    preco = preco.replace(",", ".")

    return float(preco)


def formatar_preco(preco):
    return f"{preco:,.0f}".replace(",", "X").replace(".", ",").replace("X", ".")


app.jinja_env.globals.update(formatar_preco=formatar_preco)
# Necessária para mensagens flash e sessões.


def carregar_veiculos():
    veiculos = []
    caminho = os.path.join(
        os.path.dirname(__file__), "data", "veiculos.csv"
    )
    with open(caminho, "r", encoding="utf-8-sig", newline="") as arquivo:
        leitor = csv.DictReader(arquivo, delimiter=",")

        for veiculo in leitor:
            veiculo["id"] = int(veiculo["id"])
            veiculo["preco"] = converter_preco(veiculo["preco"])
            veiculo["ano"] = int(veiculo["ano"])
            veiculo["quilometragem"] = int(
                veiculo["quilometragem"].replace(".", ""))
            # Converte as imagens do CSV em uma lista Python
            fotos = veiculo.get("imagens", "").strip()
            veiculo["imagens"] = [
                foto.strip()
                for foto in fotos.split("|")
                if foto.strip()
            ]
            # Se não houver galeria, usa a imagem principal
            imagem = veiculo.get("imagem", "").strip()

            if not veiculo["imagens"] and imagem:
                veiculo["imagens"] = [imagem]

            veiculos.append(veiculo)
    return veiculos


def obter_opcoes_filtros(veiculos):
    return {
        "localizacoes": sorted(set(v["localizacao"] for v in veiculos)),
        "marcas": sorted(set(v["marca"] for v in veiculos)),
        "modelos": sorted(set(v["modelo"] for v in veiculos))
    }


# Rota de cadastro de viuculos
registrar_rotas_cadastro(app)
registrar_rotas_login(app)
registrar_rotas_anuncios(app)
registrar_rotas_cadastro_usuario(app)
registrar_rotas_meus_anuncios(app, carregar_veiculos)
registrar_rotas_editar_anuncio(app, carregar_veiculos)
# Limita o tamanho total dos dados enviados.
# Até 8 imagens de 5 MB, mais os dados do formulário.
app.config["MAX_CONTENT_LENGTH"] = 42 * 1024 * 1024

@app.context_processor
def disponibilizar_endpoints():
    return {"endpoints_disponiveis": app.view_functions}

# Página inicial


@app.route("/")
def home():
    return render_template("home.html")


@app.route("/perfil")
def perfil():
    usuario_id = session.get("usuario_id")
    if not usuario_id:
        return redirect(url_for("login"))

    caminho = os.path.join(os.path.dirname(__file__), "data", "usuarios.csv")
    with open(caminho, "r", encoding="utf-8-sig", newline="") as arquivo:
        usuario = None
        for registro in csv.DictReader(arquivo):
            if str(registro["id_usuario"]) == str(usuario_id):
                usuario = registro
                break

    if usuario is None:
        abort(404)

    return render_template(
        "perfil.html",
        telefone=usuario["telefone"],
        idade=usuario["idade"]
    )


# Catálogo de veículos
@app.route("/catalogo")
def catalogo():
    veiculos = [
        veiculo for veiculo in carregar_veiculos()
        if veiculo.get("status") == "ativo"
    ]
    opcoes = obter_opcoes_filtros(veiculos)

    return render_template(
        "catalogo.html",
        veiculos=veiculos,
        **opcoes
    )

# Resultados da pesquisa


@app.route("/resultados-pesquisa")
def resultados_pesquisa():
    termo = request.args.get("busca", "").strip().lower()
    veiculos = [
        veiculo for veiculo in carregar_veiculos()
        if veiculo.get("status") == "ativo"
    ]
    localizacao = request.args.get("localizacao", "").strip().lower()
    marca = request.args.get("marca", "").strip().lower()
    modelo = request.args.get("modelo", "").strip().lower()

    ano_minimo = request.args.get("ano_minimo")
    ano_maximo = request.args.get("ano_maximo")
    km_maxima = request.args.get("km_maxima")
    preco_minimo = request.args.get("preco_minimo")
    preco_maximo = request.args.get("preco_maximo")
    resultados = []

    for veiculo in veiculos:
        if marca and marca != veiculo["marca"].lower():
            continue

        if modelo and modelo != veiculo["modelo"].lower():
            continue

        if localizacao and localizacao != veiculo["localizacao"].lower():
            continue

        if ano_minimo and veiculo["ano"] < int(ano_minimo):
            continue

        if ano_maximo and veiculo["ano"] > int(ano_maximo):
            continue

        if km_maxima and veiculo["quilometragem"] > int(km_maxima):
            continue

        if preco_minimo and veiculo["preco"] < float(preco_minimo):
            continue

        if preco_maximo and veiculo["preco"] > float(preco_maximo):
            continue

        if termo in veiculo["marca"].lower() or termo in veiculo["modelo"].lower():
            resultados.append(veiculo)

    opcoes = obter_opcoes_filtros(veiculos)

    return render_template(
        "catalogo.html",
        veiculos=resultados,
        **opcoes
    )


@app.route("/api/veiculos")
def api_veiculos():
    veiculos = carregar_veiculos()
    return jsonify(veiculos)

# Detalhes do veículo


@app.route("/detalhes/<int:id>")
def detalhes_veiculo(id):
    veiculo = next(
        (v for v in carregar_veiculos() if v["id"] == id),
        None
    )
    if veiculo is None:
        abort(404)

    return render_template(
        "detalhes_veiculo.html",
        veiculo=veiculo
    )


if __name__ == "__main__":
    app.run(debug=True)
