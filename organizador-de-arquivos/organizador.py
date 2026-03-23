import shutil
from pathlib import Path

CATEGORIAS = {
    'Imagens':     ['.jpg', '.jpeg', '.png', '.gif', '.bmp', '.svg', '.webp', '.ico'],
    'Videos':      ['.mp4', '.avi', '.mov', '.mkv', '.wmv', '.flv', '.webm'],
    'Audios':      ['.mp3', '.wav', '.ogg', '.flac', '.aac', '.wma'],
    'Documentos':  ['.pdf', '.doc', '.docx', '.xls', '.xlsx', '.ppt', '.pptx', '.txt', '.odt'],
    'Codigos':     ['.py', '.js', '.ts', '.html', '.css', '.java', '.c', '.cpp', '.go', '.rs'],
    'Comprimidos': ['.zip', '.rar', '.tar', '.gz', '.7z', '.bz2'],
    'Executaveis': ['.exe', '.msi', '.deb', '.dmg', '.apk'],
    'Dados':       ['.json', '.xml', '.csv', '.sql', '.db', '.yaml', '.yml'],
}


def obter_categoria(extensao):
    ext = extensao.lower()
    for categoria, extensoes in CATEGORIAS.items():
        if ext in extensoes:
            return categoria
    return 'Outros'


def organizar(pasta_alvo):
    pasta = Path(pasta_alvo)

    if not pasta.exists():
        print(f"Pasta '{pasta_alvo}' não encontrada.")
        return

    arquivos = [f for f in pasta.iterdir() if f.is_file()]

    if not arquivos:
        print("Nenhum arquivo encontrado para organizar.")
        return

    movidos = {}

    for arquivo in arquivos:
        categoria = obter_categoria(arquivo.suffix)
        destino = pasta / categoria
        destino.mkdir(exist_ok=True)

        novo_caminho = destino / arquivo.name
        contador = 1
        while novo_caminho.exists():
            novo_caminho = destino / f"{arquivo.stem}_{contador}{arquivo.suffix}"
            contador += 1

        shutil.move(str(arquivo), str(novo_caminho))
        movidos.setdefault(categoria, []).append(arquivo.name)

    print(f"\nOrganização concluída em '{pasta_alvo}':\n")
    for categoria, lista in sorted(movidos.items()):
        print(f"  [{categoria}] — {len(lista)} arquivo(s)")
        for nome in lista:
            print(f"    • {nome}")
    print()


def main():
    print("=== Organizador de Arquivos ===\n")
    pasta = input("Informe o caminho da pasta a organizar: ").strip()
    confirmar = input(f"\nOrganizar arquivos em '{pasta}'? (s/n): ").strip().lower()
    if confirmar == 's':
        organizar(pasta)
    else:
        print("Operação cancelada.")


if __name__ == "__main__":
    main()
