# App de Anotações

Aplicativo de linha de comando para gerenciar anotações com operações completas de CRUD — Criar, Ler, Atualizar e Deletar. Os dados são salvos em um arquivo JSON local.

## Como usar

```bash
python anotacoes.py
```

### Menu principal

```
=== App de Anotações ===
1. Nova anotação
2. Listar todas
3. Ler anotação
4. Editar anotação
5. Deletar anotação
0. Sair
```

### Criando uma anotação

```
Opção: 1
Título: Reunião de segunda
Conteúdo: Discutir metas do trimestre com a equipe

Anotação #1 criada com sucesso.
```

### Listando anotações

```
──────────────────────────────────────────────────
  #1 — Reunião de segunda
       Discutir metas do trimestre com a equipe
       Criado: 2024-03-01 09:00  |  Atualizado: 2024-03-01 09:00
──────────────────────────────────────────────────
```

### Editando uma anotação

```
Opção: 4
ID da anotação: 1
(Deixe em branco para manter o valor atual)
Novo título: Reunião de segunda — ATUALIZADO
Novo conteúdo:

Anotação #1 atualizada.
```

## Estrutura dos dados

As anotações são salvas em `anotacoes.json`:

```json
[
  {
    "id": 1,
    "titulo": "Reunião de segunda",
    "conteudo": "Discutir metas do trimestre com a equipe",
    "criado_em": "2024-03-01 09:00",
    "atualizado_em": "2024-03-01 09:00"
  }
]
```

## Operações disponíveis

| Operação | Descrição                              |
|----------|----------------------------------------|
| Criar    | Adiciona nova anotação com título e conteúdo |
| Listar   | Exibe todas as anotações com preview   |
| Ler      | Exibe o conteúdo completo por ID       |
| Atualizar| Edita título e/ou conteúdo por ID      |
| Deletar  | Remove anotação por ID com confirmação |

## Requisitos

- Python 3.6+
- Sem dependências externas
