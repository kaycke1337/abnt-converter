# Conversor ABNT

## Formatos suportados

- Entrada: `.docx`, `.pdf` baseado em texto
- Saída: `.docx`

## Como funciona

A ferramenta detecta o tipo de entrada, extrai o texto em blocos brutos, limpa quebras de linha ruidosas, classifica o conteúdo com heurísticas e grava um novo `.docx` com formatação no estilo ABNT.

## Arquitetura

- `loaders` cuidam da extração específica de cada formato
- `parsers` limpam e unem blocos ruidosos
- `normalizers` inferem papéis semânticos como título, heading, parágrafo, citação longa e referências
- `formatters` aplicam layout de página e regras de parágrafo
- `exporters` constroem o `.docx` final
- `pipeline` conecta todo o fluxo de conversão

## Trade-offs

O conversor prioriza heurísticas previsíveis em vez de reconstrução pesada de documentos. Isso deixa o código mais fácil de manter, mas também significa que algumas entradas ambíguas ainda vão exigir revisão manual.

## Problemas tratados

- quebras de linha inconsistentes vindas do texto extraído
- detecção de títulos de seção por padrões numerados e em caixa alta
- inferência de título a partir do primeiro bloco forte
- coleta de referências após um heading de referências
- formatação base ABNT para margens, espaçamento, recuo e paginação

## Como executar o script

```bash
python -m pip install -e .[dev]
python main.py input.docx output.docx
python -m pytest -q
```

