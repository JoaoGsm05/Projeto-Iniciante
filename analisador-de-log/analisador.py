import re
import sys
from pathlib import Path
from collections import Counter
from datetime import datetime

PADROES = {
    'erro':    re.compile(r'\b(ERROR|ERRO|error|erro)\b'),
    'aviso':   re.compile(r'\b(WARNING|WARN|AVISO|warning|warn)\b'),
    'info':    re.compile(r'\b(INFO|info)\b'),
    'critico': re.compile(r'\b(CRITICAL|FATAL|CRITICO|critical|fatal)\b'),
    'ip':      re.compile(r'\b(?:\d{1,3}\.){3}\d{1,3}\b'),
    'data':    re.compile(r'\d{4}-\d{2}-\d{2}'),
    'hora':    re.compile(r'\b\d{2}:\d{2}:\d{2}\b'),
    'status_http': re.compile(r'\b[1-5]\d{2}\b'),
}

def analisar_arquivo(caminho):
    arquivo = Path(caminho)

    if not arquivo.exists():
        print(f"Arquivo '{caminho}' não encontrado.")
        return

    with open(arquivo, 'r', encoding='utf-8', errors='ignore') as f:
        linhas = f.readlines()

    total = len(linhas)
    contagens = {nivel: 0 for nivel in ['critico', 'erro', 'aviso', 'info']}
    ips_encontrados = Counter()
    status_http = Counter()
    datas = set()

    erros_detalhe = []
    criticos_detalhe = []

    for i, linha in enumerate(linhas, start=1):
        for nivel in ['critico', 'erro', 'aviso', 'info']:
            if PADROES[nivel].search(linha):
                contagens[nivel] += 1
                if nivel == 'erro' and len(erros_detalhe) < 5:
                    erros_detalhe.append((i, linha.strip()))
                if nivel == 'critico' and len(criticos_detalhe) < 5:
                    criticos_detalhe.append((i, linha.strip()))

        for ip in PADROES['ip'].findall(linha):
            ips_encontrados[ip] += 1

        for status in PADROES['status_http'].findall(linha):
            status_http[status] += 1

        for data in PADROES['data'].findall(linha):
            datas.add(data)

    print(f"\n{'=' * 50}")
    print(f"  Relatório de Análise: {arquivo.name}")
    print(f"{'=' * 50}")
    print(f"\n  Total de linhas analisadas : {total}")
    print(f"\n  Ocorrências por nível:")
    print(f"    CRÍTICO  : {contagens['critico']}")
    print(f"    ERRO     : {contagens['erro']}")
    print(f"    AVISO    : {contagens['aviso']}")
    print(f"    INFO     : {contagens['info']}")

    if datas:
        datas_ord = sorted(datas)
        print(f"\n  Período coberto:")
        print(f"    De {datas_ord[0]} até {datas_ord[-1]}")

    if ips_encontrados:
        print(f"\n  IPs mais frequentes:")
        for ip, qtd in ips_encontrados.most_common(5):
            print(f"    {ip} — {qtd}x")

    if status_http:
        erros_4xx_5xx = {k: v for k, v in status_http.items() if k.startswith(('4', '5'))}
        if erros_4xx_5xx:
            print(f"\n  Códigos HTTP de erro (4xx/5xx):")
            for status, qtd in sorted(erros_4xx_5xx.items(), key=lambda x: -x[1]):
                print(f"    {status} — {qtd}x")

    if criticos_detalhe:
        print(f"\n  Primeiros eventos CRÍTICOS:")
        for num, texto in criticos_detalhe:
            print(f"    Linha {num}: {texto[:100]}")

    if erros_detalhe:
        print(f"\n  Primeiros erros encontrados:")
        for num, texto in erros_detalhe:
            print(f"    Linha {num}: {texto[:100]}")

    print(f"\n{'=' * 50}\n")

def gerar_log_exemplo(caminho='exemplo.log'):
    linhas = [
        "2024-03-01 08:00:01 INFO Servidor iniciado na porta 8080",
        "2024-03-01 08:01:15 INFO Conexão aceita de 192.168.1.10",
        "2024-03-01 08:02:30 WARNING Uso de memória acima de 80%",
        "2024-03-01 08:03:45 ERROR Falha ao conectar ao banco de dados 10.0.0.5",
        "2024-03-01 08:04:00 INFO Tentando reconexão...",
        "2024-03-01 08:04:10 ERROR Timeout na conexão com 10.0.0.5 — HTTP 503",
        "2024-03-01 08:05:00 CRITICAL Serviço indisponível — reiniciando processo",
        "2024-03-01 08:05:30 INFO Processo reiniciado com sucesso",
        "2024-03-01 08:06:00 INFO Requisição de 192.168.1.22 — HTTP 200",
        "2024-03-01 08:07:00 WARNING Certificado SSL expira em 3 dias",
        "2024-03-01 08:08:00 ERROR Arquivo de configuração corrompido — HTTP 500",
        "2024-03-01 08:09:00 INFO Backup concluído",
    ]
    with open(caminho, 'w', encoding='utf-8') as f:
        f.write('\n'.join(linhas))
    print(f"Arquivo de exemplo criado: {caminho}")

def main():
    print("=== Analisador de Log ===\n")
    print("1. Analisar arquivo de log")
    print("2. Gerar arquivo de exemplo e analisar")
    opcao = input("\nEscolha uma opção: ").strip()

    if opcao == '1':
        caminho = input("Caminho do arquivo de log: ").strip()
        analisar_arquivo(caminho)
    elif opcao == '2':
        gerar_log_exemplo('exemplo.log')
        analisar_arquivo('exemplo.log')
    else:
        print("Opção inválida.")

if __name__ == "__main__":
    main()
