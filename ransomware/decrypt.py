from cryptography.fernet import Fernet
import os


def carregar_chave():
    return open("chave.key", "rb").read()


def descriptografar_arquivo(arquivo, chave):
    f = Fernet(chave)
    with open(arquivo, "rb") as file:
        dados = file.read()
    dados_descriptografados = f.decrypt(dados)
    with open(arquivo, "wb") as file:
        file.write(dados_descriptografados)


def encontrar_arquivos(diretorio):
    lista = []
    ignorar = {"ransoware.py", "descriptografar.py", "LEIA ISSO.txt"}
    for raiz, _, arquivos in os.walk(diretorio):
        for nome in arquivos:
            caminho = os.path.join(raiz, nome)
            if nome in ignorar or nome.endswith(".key"):
                continue
            lista.append(caminho)
    return lista


def main():
    chave = carregar_chave()
    arquivos = encontrar_arquivos("Arquivos_testes")
    for arquivo in arquivos:
        try:
            descriptografar_arquivo(arquivo, chave)
            print(f"OK: {arquivo}")
        except Exception as e:
            # Arquivo que não foi criptografado (ou já foi) — não aborta o resto
            print(f"Pulado ({type(e).__name__}): {arquivo}")
    print("Processo concluído.")


if __name__ == "__main__":
    main()
