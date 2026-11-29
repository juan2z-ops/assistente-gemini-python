import os
import sys
from google import genai


def main() -> None:
    if not os.getenv("GEMINI_API_KEY"):
        print("Erro: defina a variável de ambiente GEMINI_API_KEY antes de executar.")
        print("Exemplo (PowerShell): $env:GEMINI_API_KEY='sua_chave_aqui'")
        sys.exit(1)

    # O cliente lê automaticamente a variável de ambiente GEMINI_API_KEY
    client = genai.Client()
    chat = client.chats.create(model="gemini-2.5-flash")

    print("Gemini conectado! Digite 'sair' para encerrar.\n")

    while True:
        try:
            pergunta = input("Você: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nEncerrando...")
            break

        if not pergunta:
            continue

        if pergunta.lower() in ["sair", "exit"]:
            print("Encerrando...")
            break

        try:
            resposta = chat.send_message(pergunta)
            print(f"\nGemini: {resposta.text}\n")
        except Exception as erro:
            print(f"\nErro ao consultar a API: {erro}\n")


if __name__ == "__main__":
    main()
