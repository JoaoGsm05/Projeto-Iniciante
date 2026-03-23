# Analisador de Log

Ferramenta de linha de comando para analisar arquivos de log usando expressões regulares. Extrai estatísticas, IPs, datas, status HTTP e destaca eventos críticos.

## Como usar

```bash
python analisador.py
```

Escolha entre analisar um arquivo existente ou gerar um exemplo automaticamente:

```
=== Analisador de Log ===

1. Analisar arquivo de log
2. Gerar arquivo de exemplo e analisar

Escolha uma opção: 2
```

### Exemplo de saída

```
==================================================
  Relatório de Análise: exemplo.log
==================================================

  Total de linhas analisadas : 12

  Ocorrências por nível:
    CRÍTICO  : 1
    ERRO     : 3
    AVISO    : 2
    INFO     : 6

  Período coberto:
    De 2024-03-01 até 2024-03-01

  IPs mais frequentes:
    10.0.0.5 — 2x
    192.168.1.10 — 1x

  Códigos HTTP de erro (4xx/5xx):
    503 — 1x
    500 — 1x
==================================================
```

## Padrões detectados via Regex

- Níveis de log: `ERROR`, `WARNING`, `INFO`, `CRITICAL` (e equivalentes em português)
- Endereços IP (IPv4)
- Datas no formato `YYYY-MM-DD`
- Horários no formato `HH:MM:SS`
- Códigos de status HTTP

## Requisitos

- Python 3.6+
