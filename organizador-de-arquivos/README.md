# Organizador de Arquivos

Organiza automaticamente os arquivos de uma pasta, separando-os por categoria em subpastas.

## Como usar

```bash
python organizador.py
```

Informe o caminho da pasta que deseja organizar:

```
=== Organizador de Arquivos ===

Informe o caminho da pasta a organizar: C:\Users\Dell\Downloads

Organização concluída em 'C:\Users\Dell\Downloads':

  [Documentos] — 3 arquivo(s)
    • relatorio.pdf
    • planilha.xlsx
    • notas.txt
  [Imagens] — 2 arquivo(s)
    • foto.jpg
    • logo.png
```

## Categorias

| Pasta         | Extensões                                         |
|---------------|---------------------------------------------------|
| Imagens       | .jpg, .jpeg, .png, .gif, .bmp, .svg, .webp        |
| Videos        | .mp4, .avi, .mov, .mkv, .wmv, .flv                |
| Audios        | .mp3, .wav, .ogg, .flac, .aac                     |
| Documentos    | .pdf, .doc, .docx, .xls, .xlsx, .txt              |
| Codigos       | .py, .js, .html, .css, .java, .c, .cpp            |
| Comprimidos   | .zip, .rar, .tar, .gz, .7z                        |
| Executaveis   | .exe, .msi, .deb, .dmg                            |
| Dados         | .json, .xml, .csv, .sql, .yaml                    |
| Outros        | Qualquer extensão não listada                     |

> Arquivos com nome duplicado recebem um sufixo numérico automaticamente.

## Requisitos

- Python 3.6+
