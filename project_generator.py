import os
import subprocess
import argparse
from typing import List

def create_directory_structure(project_name: str):
    # Define diretórios e arquivos base
    directories = [
        f"{project_name}",
        f"{project_name}/src",
        f"{project_name}/tests",
    ]
    files = {
        f"{project_name}/README.md": f"# {project_name}\n\nDescrição do seu projeto aqui.",
        f"{project_name}/src/__init__.py": "",
        f"{project_name}/requirements.txt": "",
        f"{project_name}/.gitignore": "*.pyc\n__pycache__/",
    }

    # Cria diretórios
    for directory in directories:
        os.makedirs(directory, exist_ok=True)

    # Cria arquivos
    for filepath, content in files.items():
        with open(filepath, "w") as file:
            file.write(content)

    print(f"Estrutura do projeto '{project_name}' criada com sucesso!")

def install_dependencies(dependencies: List[str], project_name: str):
    if dependencies:
        print("\nInstalando dependências...")
        subprocess.run(["pip", "install", *dependencies], check=True)

        # Atualiza arquivo requirements.txt
        requirements_path = f"{project_name}/requirements.txt"
        with open(requirements_path, "w") as req_file:
            req_file.write("\n".join(dependencies))
        
        print("\nAs seguintes dependências foram instaladas e adicionadas ao requirements.txt:")
        for dep in dependencies:
            print(f" - {dep}")

def initialize_git(project_name: str):
    print("\nInicializando repositório Git...")
    os.chdir(project_name)
    subprocess.run(["git", "init"], check=True)
    subprocess.run(["git", "add", "."], check=True)
    subprocess.run(["git", "commit", "-m", "Initial commit"], check=True)
    print("Repositório Git inicializado com sucesso!")

def main():
    parser = argparse.ArgumentParser(description="Gerador de Projetos Python")
    parser.add_argument("project_name", help="Nome do projeto Python")
    parser.add_argument(
        "--dependencies", 
        nargs="+", 
        default=[], 
        help="Lista de dependências do projeto (ex: flask requests)"
    )
    parser.add_argument(
        "--git", 
        action="store_true", 
        help="Inicializar repositório Git para o projeto"
    )
    args = parser.parse_args()

    # Passos
    create_directory_structure(args.project_name)
    install_dependencies(args.dependencies, args.project_name)
    if args.git:
        initialize_git(args.project_name)

    print("\n🎉 Projeto criado com sucesso!")

if __name__ == "__main__":
    main()