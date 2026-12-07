import os
from flask import Flask
# Rotas públicas
from routes.home import registrar_rotas_home
from routes.catalogo import registrar_rotas_catalogo
from routes.detalhes import registrar_rotas_detalhes
from routes.api_veiculos import registrar_rotas_api_veiculos
# Rotas de autenticação
from routes.login import registrar_rotas_login
from routes.cadastro_usuario import registrar_rotas_cadastro_usuario
from routes.perfil import registrar_rotas_perfil
# Rotas de gerenciamento de anúncios
from routes.cadastro import registrar_rotas_cadastro
from routes.anuncios import registrar_rotas_anuncios
from routes.meus_anuncios import registrar_rotas_meus_anuncios
from routes.editar_anuncio import registrar_rotas_editar_anuncio
# Serviços
from services.veiculos import (carregar_veiculos, formatar_preco)
# Admin
from routes.admin import registrar_rotas_admin
from services.sessao import administrador_autorizado

from routes.editar_dados import registrar_rotas_editar_dados

# =====================================================
# CONFIGURAÇÃO DA APLICAÇÃO
# =====================================================
app = Flask(__name__)

app.config["SECRET_KEY"] = os.environ.get(
    "FLASK_SECRET_KEY",
    "chave-apenas-para-desenvolvimento-local"
)

app.config["MAX_CONTENT_LENGTH"] = 42 * 1024 * 1024
# =====================================================
# FUNÇÕES DISPONÍVEIS NOS TEMPLATES
# =====================================================
app.jinja_env.globals.update(
    formatar_preco=formatar_preco,
    administrador_autorizado=administrador_autorizado
)



@app.context_processor
def disponibilizar_endpoints():
    return {
        "endpoints_disponiveis": app.view_functions
    }


# =====================================================
# REGISTRO DAS ROTAS PÚBLICAS
# =====================================================
registrar_rotas_home(app)
registrar_rotas_catalogo(app)
registrar_rotas_detalhes(app)
registrar_rotas_api_veiculos(app)
# =====================================================
# REGISTRO DAS ROTAS DE AUTENTICAÇÃO
# =====================================================
registrar_rotas_login(app)
registrar_rotas_editar_dados(app)
registrar_rotas_cadastro_usuario(app)
registrar_rotas_perfil(app)
# =====================================================
# REGISTRO DAS ROTAS DE ANÚNCIOS
# =====================================================
registrar_rotas_cadastro(app)
registrar_rotas_anuncios(app)
registrar_rotas_meus_anuncios(app, carregar_veiculos)
registrar_rotas_editar_anuncio(app, carregar_veiculos)
# =====================================================
# REGISTRO DAS ROTAS ADMIN
# =====================================================
registrar_rotas_admin(app)
# =====================================================
# EXECUÇÃO DA APLICAÇÃO
# =====================================================
if __name__ == "__main__":
    app.run(debug=True)
