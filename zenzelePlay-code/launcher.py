import subprocess
import os
import logging

def run_main():
    try:
        code_path = os.path.join(os.getcwd(), "zenzelePlay-code")

        if not os.path.exists(code_path):
            print(f"Erro: O diretório {code_path} não foi encontrado.")
            print(f"Erro: O diretório {code_path} não foi encontrado.")
            return

        os.chdir(code_path)
        print(f"Entrando na pasta {code_path}...")
        print("Entrando na pasta do ZenzelePlay...")
        print("Executando o ZenzelePlay...")

        subprocess.run(["python", "main.py"], check=True)
    except subprocess.CalledProcessError as e:
        logging.error(f"Erro ao executar o main.py: {e}")
        print(f"Erro ao executar o main.py: {e}")
    except Exception as e:
        print(f"Erro inesperado: {e}")
        print(f"Erro inesperado: {e}")
    finally:
        input("Pressione Enter para sair...")


if __name__ == "__main__":
    run_main()
