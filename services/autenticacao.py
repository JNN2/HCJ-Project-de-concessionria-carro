import csv
import os
from werkzeug.security import check_password_hash


CAMINHO_CSV = os.path.join(os.path.dirname(__file__), "..", "data", "usuarios.csv")


def buscar_usuario_por_email(email):
    email = email.strip().lower()
    with open( CAMINHO_CSV, "r", encoding="utf-8-sig", newline="") as arquivo:
        leitor = csv.DictReader(arquivo)
        for usuario in leitor:
            email_cadastrado = usuario["email"].strip().lower()
            if email_cadastrado == email:
                return usuario
    return None

def buscar_usuario_id(usuario_id):
    with open(CAMINHO_CSV, "r", encoding="utf-8-sig", newline="") as arquivo:
        for usuario in csv.DictReader(arquivo):
            if usuario["id_usuario"] == str(usuario_id):
                return usuario
    return None

def verificar_credenciais(email, senha):
    usuario = buscar_usuario_por_email(email)
    if usuario is None:
        return None

    senha_hash = usuario["senha"]
    if not check_password_hash(senha_hash, senha):
        return None

    return {
        "id_usuario": int(usuario["id_usuario"]),
        "nome": usuario["nome"],
        "email": usuario["email"]
    }
