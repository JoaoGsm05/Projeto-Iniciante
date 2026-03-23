import urllib.request
import urllib.error
import socket
import time
from urllib.parse import urlparse

STATUS_DESCRICAO = {
    200: "OK",
    201: "Criado",
    204: "Sem Conteúdo",
    301: "Movido Permanentemente",
    302: "Redirecionamento Temporário",
    400: "Requisição Inválida",
    401: "Não Autorizado",
    403: "Acesso Proibido",
    404: "Não Encontrado",
    408: "Timeout da Requisição",
    429: "Muitas Requisições",
    500: "Erro Interno do Servidor",
    502: "Bad Gateway",
    503: "Serviço Indisponível",
    504: "Gateway Timeout",
}

def normalizar_url(url):
    url = url.strip()
    if not url.startswith(('http://', 'https://')):
        url = 'https://' + url
    return url

def verificar_url(url, timeout=10):
    url = normalizar_url(url)

    try:
        inicio = time.time()
        requisicao = urllib.request.Request(
            url,
            headers={'User-Agent': 'Mozilla/5.0 (verificador-de-url/1.0)'}
        )
        with urllib.request.urlopen(requisicao, timeout=timeout) as resposta:
            status = resposta.status
            tempo_ms = int((time.time() - inicio) * 1000)
            descricao = STATUS_DESCRICAO.get(status, "Status desconhecido")
            return {
                'url': url,
                'status': status,
                'descricao': descricao,
                'tempo_ms': tempo_ms,
                'online': True,
            }

    except urllib.error.HTTPError as e:
        descricao = STATUS_DESCRICAO.get(e.code, "Erro HTTP")
        return {'url': url, 'status': e.code, 'descricao': descricao, 'tempo_ms': None, 'online': False}

    except urllib.error.URLError as e:
        motivo = str(e.reason)
        if 'timed out' in motivo.lower():
            return {'url': url, 'status': None, 'descricao': 'Timeout — sem resposta', 'tempo_ms': None, 'online': False}
        return {'url': url, 'status': None, 'descricao': f'URL inválida ou inacessível', 'tempo_ms': None, 'online': False}

    except socket.timeout:
        return {'url': url, 'status': None, 'descricao': 'Timeout de conexão', 'tempo_ms': None, 'online': False}

    except Exception as e:
        return {'url': url, 'status': None, 'descricao': f'Erro inesperado: {type(e).__name__}', 'tempo_ms': None, 'online': False}

def exibir_resultado(resultado):
    icone = "✓" if resultado['online'] else "✗"
    status_str = str(resultado['status']) if resultado['status'] else "---"
    tempo_str = f"{resultado['tempo_ms']}ms" if resultado['tempo_ms'] is not None else "---"

    print(f"  [{icone}] {resultado['url']}")
    print(f"       Status : {status_str} — {resultado['descricao']}")
    if resultado['online']:
        print(f"       Tempo  : {tempo_str}")
    print()

def verificar_lista(urls):
    print(f"\nVerificando {len(urls)} URL(s)...\n")
    online = 0
    offline = 0

    for url in urls:
        resultado = verificar_url(url)
        exibir_resultado(resultado)
        if resultado['online']:
            online += 1
        else:
            offline += 1

    print(f"  Resumo: {online} online | {offline} offline\n")

def main():
    print("=== Verificador de Status de URL ===\n")
    print("1. Verificar uma URL")
    print("2. Verificar várias URLs (uma por linha)")
    print("3. Verificar URLs de um arquivo .txt")
    opcao = input("\nEscolha uma opção: ").strip()

    if opcao == '1':
        url = input("URL: ").strip()
        resultado = verificar_url(url)
        print()
        exibir_resultado(resultado)

    elif opcao == '2':
        print("Digite as URLs (linha em branco para finalizar):")
        urls = []
        while True:
            linha = input().strip()
            if not linha:
                break
            urls.append(linha)
        if urls:
            verificar_lista(urls)
        else:
            print("Nenhuma URL informada.")

    elif opcao == '3':
        caminho = input("Caminho do arquivo .txt: ").strip()
        try:
            with open(caminho, 'r', encoding='utf-8') as f:
                urls = [linha.strip() for linha in f if linha.strip()]
            if urls:
                verificar_lista(urls)
            else:
                print("Arquivo vazio.")
        except FileNotFoundError:
            print(f"Arquivo '{caminho}' não encontrado.")
    else:
        print("Opção inválida.")

if __name__ == "__main__":
    main()
