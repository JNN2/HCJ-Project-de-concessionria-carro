from datetime import date
from decimal import Decimal, InvalidOperation

# Opções permitidas nos formulários.
MARCAS = {"BMW", "Chevrolet", "Fiat", "Ford", "Honda", "Hyundai", "Toyota", "Volkswagen", "BYD", "GWM", "Jeep", "Mercedes-Benz", "Audi", "Porsche", "Renault", "Volvo", "Ferrari", "McLaren", "Lamborghini", "Outra"}

COMBUSTIVEIS = {"Gasolina", "Etanol", "Flex", "Diesel", "Elétrico", "Híbrido"}

TRANSMISSOES = {"Manual", "Automático", "CVT", "Automatizado"}

CARROCERIAS = {"Sedã", "Hatch", "SUV", "Picape", "Cupê", "Conversível"}

CAMPOS = {
    "marca": "Marca",
    "modelo": "Modelo",
    "ano": "Ano",
    "preco": "Preço",
    "combustivel": "Combustível",
    "transmissao": "Câmbio",
    "localizacao": "Localização",
    "carroceria": "Carroceria",
    "cor": "Cor",
    "quilometragem": "Quilometragem",
    "descricao": "Descrição",
}


def validar_dados(dados):
    """Valida os dados de cadastro e edição."""
    erros = {}
    # Verifica os campos obrigatórios.
    for campo, nome in CAMPOS.items():
        if not dados[campo]:
            erros[campo] = f"O campo {nome} é obrigatório."

    # Verifica as opções permitidas.
    opcoes = {
        "marca": MARCAS,
        "combustivel": COMBUSTIVEIS,
        "transmissao": TRANSMISSOES,
        "carroceria": CARROCERIAS,
    }

    for campo, permitidas in opcoes.items():
        if dados[campo] and dados[campo] not in permitidas:
            erros[campo] = ( f"Selecione uma opção válida para {CAMPOS[campo]}." )
    # Verifica o tamanho dos textos.
    limites = {
        "modelo": (2, 80),
        "localizacao": (3, 120),
        "cor": (2, 40),
        "descricao": (10, 500),
    }
    for campo, (minimo, maximo) in limites.items():
        valor = dados[campo]
        if valor and not minimo <= len(valor) <= maximo:
            erros[campo] = (
                f"{CAMPOS[campo]} deve ter entre "
                f"{minimo} e {maximo} caracteres."
            )
    # Valida o ano.
    ano_maximo = date.today().year + 1
    if dados["ano"]:
        try:
            ano = int(dados["ano"])
            if not 1900 <= ano <= ano_maximo:
                raise ValueError
        
        except ValueError:
            erros["ano"] = ( f"Informe um ano entre 1900 e {ano_maximo}.")
    # Valida a quilometragem.
    if dados["quilometragem"]:
        try:
            if int(dados["quilometragem"]) < 0:
                raise ValueError

        except ValueError:
            erros["quilometragem"] = (
                "Informe uma quilometragem inteira "
                "maior ou igual a zero."
            )
    # Valida o preço.
    if dados["preco"]:
        try:
            preco = Decimal(dados["preco"])
            if not preco.is_finite() or preco <= 0:
                raise ValueError

            if preco != preco.quantize(Decimal("0.01")):
                raise ValueError
            
        except (InvalidOperation, ValueError):
            erros["preco"] = (
                "Informe um preço maior que zero "
                "com no máximo duas casas decimais."
            )
    return erros

def formatar_preco_csv(preco):
    """Converte o preço para o formato utilizado no CSV."""
    return f"{Decimal(preco):.2f}".replace(".", ",")