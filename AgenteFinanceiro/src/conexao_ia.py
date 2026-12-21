
import os
import json

from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI

from src.contexto import preparar_contexto


# Identifica a pasta principal do projeto
BASE_DIR = Path(__file__).resolve().parent.parent

# Carrega as variáveis do arquivo .env
load_dotenv(BASE_DIR / ".env")

# Obtém a chave da API
api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise ValueError("Chave da API não encontrada no arquivo .env")

# Inicializa o cliente da OpenAI
cliente = OpenAI(api_key=api_key)


def carregar_prompt():

    arquivo_prompt = BASE_DIR / "docs" / "03-prompts.md"

    return arquivo_prompt.read_text(encoding="utf-8")


def perguntar_ia(pergunta):

    # Carrega as instruções do agente
    prompt = carregar_prompt()

    # Obtém o contexto financeiro
    contexto = preparar_contexto()

    # Converte o contexto para JSON
    contexto_json = json.dumps(
        contexto,
        indent=4,
        ensure_ascii=False
    )

    # Organiza as informações enviadas à IA
    entrada = f"""
    CONTEXTO FINANCEIRO:

    {contexto_json}

    PERGUNTA DO USUÁRIO:

    {pergunta}
    """

    # Envia a solicitação para a OpenAI
    resposta = cliente.responses.create(
        model="gpt-4.1-mini",
        instructions=prompt,
        input=entrada
    )

    return resposta.output_text


if __name__ == "__main__":

    pergunta = "Quanto tenho para entrada no apartamento?"

    resposta = perguntar_ia(pergunta)

    print("\n--- RESPOSTA DO MEU ASSISTENTE FINANCEIRO ---")
    print(resposta)
