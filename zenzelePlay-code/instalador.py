import os
import subprocess
import sys
import platform


def get_python_executable():
    if platform.system() == "Windows":
        return "python"
    return sys.executable


def install_python():
    print("Verificando versão do Python...")
    try:
        output = subprocess.check_output([get_python_executable(), "--version"], text=True)
        if "3.10" in output:
            print("Python 3.10 já está instalado.")
            return
    except Exception:
        print("Python não está instalado ou não está na versão correta.")

    print("Baixando e instalando Python 3.10...")
    python_installer_url = "https://www.python.org/ftp/python/3.10.11/python-3.10.11-amd64.exe"
    installer_path = "python_installer.exe"
    subprocess.run(["curl", "-o", installer_path, python_installer_url], check=True)
    subprocess.run([installer_path, "/quiet", "InstallAllUsers=1", "PrependPath=1"], check=True)
    os.remove(installer_path)
    print("Python 3.10 instalado com sucesso.")


def install_pip():
    print("Verificando se o pip está instalado...")
    try:
        subprocess.run([get_python_executable(), "-m", "pip", "--version"], check=True, text=True)
        print("Pip já está instalado.")
    except subprocess.CalledProcessError:
        print("Pip não encontrado. Instalando o pip...")
        get_pip_url = "https://bootstrap.pypa.io/get-pip.py"
        get_pip_script = "get-pip.py"
        subprocess.run(["curl", "-o", get_pip_script, get_pip_url], check=True)
        subprocess.run([get_python_executable(), get_pip_script], check=True)
        os.remove(get_pip_script)
        print("Pip instalado com sucesso.")


def install_requirements():
    code_path = os.path.join(os.getcwd(), "zenzelePlay-code")

    if not os.path.exists(code_path):
        print(f"Erro: O diretório {code_path} não foi encontrado.")
        sys.exit(1)

    os.chdir(code_path)
    print(f"Entrando na pasta {code_path}...")
    print("Instalando bibliotecas necessárias...")

    subprocess.run([get_python_executable(), "-m", "pip", "install", "--upgrade", "pip"], check=True)
    subprocess.run([get_python_executable(), "-m", "pip", "install", "-r", "requirements.txt"], check=True)


def installation_complete():
    print("A instalação do ZenzelePlay foi concluída com sucesso!")


if __name__ == "__main__":
    try:
        if platform.system() == "Windows":
            install_python()
            install_pip()
            install_requirements()
            installation_complete()
        else:
            print("Este instalador foi projetado para sistemas Windows.")
    except Exception as e:
        print(f"Erro durante a instalação: {e}")
    finally:
        input("Pressione Enter para sair...")
