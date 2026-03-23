# Verificador de Status de URL

Verifica se URLs estão online, exibindo o código de status HTTP e o tempo de resposta. Suporta verificação individual, múltiplas URLs e leitura a partir de arquivo.

## Como usar

```bash
python verificador.py
```

```
=== Verificador de Status de URL ===

1. Verificar uma URL
2. Verificar várias URLs (uma por linha)
3. Verificar URLs de um arquivo .txt

Escolha uma opção:
```

### Exemplo de saída

```
Verificando 3 URL(s)...

  [✓] https://github.com
       Status : 200 — OK
       Tempo  : 312ms

  [✓] https://python.org
       Status : 200 — OK
       Tempo  : 287ms

  [✗] https://site-inexistente.xyz
       Status : --- — URL inválida ou inacessível

  Resumo: 2 online | 1 offline
```

### Arquivo de URLs (opção 3)

Crie um arquivo `.txt` com uma URL por linha:

```
github.com
python.org
google.com
```

## Funcionalidades

- Verifica código de status HTTP com descrição em português
- Mede tempo de resposta em milissegundos
- Aceita URLs com ou sem `https://`
- Suporta verificação em lote via arquivo `.txt`
- Trata timeouts e erros de conexão com clareza

## Requisitos

- Python 3.6+
- Sem dependências externas (usa apenas a biblioteca padrão)
