import json
import os
from pathlib import Path
from datetime import datetime

ARQUIVO_DADOS = Path(__file__).parent / 'anotacoes.json'

def carregar():
    if not ARQUIVO_DADOS.exists():
        return []
    with open(ARQUIVO_DADOS, 'r', encoding='utf-8') as f:
        return json.load(f)

def salvar(anotacoes):
    with open(ARQUIVO_DADOS, 'w', encoding='utf-8') as f:
        json.dump(anotacoes, f, ensure_ascii=False, indent=2)

def proximo_id(anotacoes):
    if not anotacoes:
        return 1
    return max(a['id'] for a in anotacoes) + 1

def criar(titulo, conteudo):
    anotacoes = carregar()
    nova = {
        'id': proximo_id(anotacoes),
        'titulo': titulo,
        'conteudo': conteudo,
        'criado_em': datetime.now().strftime('%Y-%m-%d %H:%M'),
        'atualizado_em': datetime.now().strftime('%Y-%m-%d %H:%M'),
    }
    anotacoes.append(nova)
    salvar(anotacoes)
    print(f"\nAnotação #{nova['id']} criada com sucesso.\n")

def listar():
    anotacoes = carregar()
    if not anotacoes:
        print("\nNenhuma anotação encontrada.\n")
        return
    print(f"\n{'─' * 50}")
    for a in anotacoes:
        print(f"  #{a['id']} — {a['titulo']}")
        print(f"       {a['conteudo'][:60]}{'...' if len(a['conteudo']) > 60 else ''}")
        print(f"       Criado: {a['criado_em']}  |  Atualizado: {a['atualizado_em']}")
        print(f"{'─' * 50}")
    print()

def ler(id_anotacao):
    anotacoes = carregar()
    for a in anotacoes:
        if a['id'] == id_anotacao:
            print(f"\n{'─' * 50}")
            print(f"  #{a['id']} — {a['titulo']}")
            print(f"{'─' * 50}")
            print(f"\n{a['conteudo']}\n")
            print(f"  Criado em    : {a['criado_em']}")
            print(f"  Atualizado em: {a['atualizado_em']}")
            print(f"{'─' * 50}\n")
            return
    print(f"\nAnotação #{id_anotacao} não encontrada.\n")

def atualizar(id_anotacao, novo_titulo=None, novo_conteudo=None):
    anotacoes = carregar()
    for a in anotacoes:
        if a['id'] == id_anotacao:
            if novo_titulo:
                a['titulo'] = novo_titulo
            if novo_conteudo:
                a['conteudo'] = novo_conteudo
            a['atualizado_em'] = datetime.now().strftime('%Y-%m-%d %H:%M')
            salvar(anotacoes)
            print(f"\nAnotação #{id_anotacao} atualizada.\n")
            return
    print(f"\nAnotação #{id_anotacao} não encontrada.\n")

def deletar(id_anotacao):
    anotacoes = carregar()
    nova_lista = [a for a in anotacoes if a['id'] != id_anotacao]
    if len(nova_lista) == len(anotacoes):
        print(f"\nAnotação #{id_anotacao} não encontrada.\n")
        return
    salvar(nova_lista)
    print(f"\nAnotação #{id_anotacao} removida.\n")

def menu():
    print("\n=== App de Anotações ===")
    print("1. Nova anotação")
    print("2. Listar todas")
    print("3. Ler anotação")
    print("4. Editar anotação")
    print("5. Deletar anotação")
    print("0. Sair")

def main():
    while True:
        menu()
        opcao = input("\nOpção: ").strip()

        if opcao == '0':
            print("Encerrando.\n")
            break

        elif opcao == '1':
            titulo = input("Título: ").strip()
            conteudo = input("Conteúdo: ").strip()
            if titulo and conteudo:
                criar(titulo, conteudo)
            else:
                print("Título e conteúdo são obrigatórios.\n")

        elif opcao == '2':
            listar()

        elif opcao == '3':
            try:
                id_num = int(input("ID da anotação: ").strip())
                ler(id_num)
            except ValueError:
                print("ID inválido.\n")

        elif opcao == '4':
            try:
                id_num = int(input("ID da anotação: ").strip())
                print("(Deixe em branco para manter o valor atual)")
                novo_titulo = input("Novo título: ").strip()
                novo_conteudo = input("Novo conteúdo: ").strip()
                atualizar(id_num, novo_titulo or None, novo_conteudo or None)
            except ValueError:
                print("ID inválido.\n")

        elif opcao == '5':
            try:
                id_num = int(input("ID da anotação: ").strip())
                confirmar = input(f"Confirma remoção da anotação #{id_num}? (s/n): ").strip().lower()
                if confirmar == 's':
                    deletar(id_num)
                else:
                    print("Operação cancelada.\n")
            except ValueError:
                print("ID inválido.\n")

        else:
            print("Opção inválida.\n")

if __name__ == "__main__":
    main()
