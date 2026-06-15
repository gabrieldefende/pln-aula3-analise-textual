# Aula 3 — Análise Textual Avançada com spaCy

## Objetivo da aula

Aprofundar o uso do **spaCy** em tarefas práticas de PLN: análise morfossintática, extração de entidades, similaridade semântica e construção de um mini analisador de notícias, consolidando os conceitos da aula anterior com exercícios progressivos.

## Conteúdo do repositório

| Arquivo | Descrição |
|---------|-----------|
| `exemplo1.ipynb` | Exemplos introdutórios de processamento |
| `exemplo2.ipynb` | Continuação dos exemplos de análise |
| `exemplo3.ipynb` | Pipeline completo: tokens, lemas, POS, NER e embeddings |
| `exemplo1.py` | Versão em script Python do exemplo 1 |
| `exerciciosGabrielDefende.ipynb` | 9 exercícios: tokens, lemas, NER, frequência, similaridade e análise sintática |

## O que foi aprendido

- Aplicação prática do pipeline spaCy em textos reais
- Filtragem de tokens por classe gramatical
- Cálculo de **frequência de palavras** e estatísticas textuais
- Extração e contagem de **entidades nomeadas** (NER)
- Construção de um **mini analisador de notícias**
- **Análise sintática** de dependências entre termos
- **Similaridade semântica** entre palavras usando vetores do modelo

## Dependências

```bash
pip install spacy
python -m spacy download pt_core_news_sm
```

## Como executar

1. Comece pelos notebooks `exemplo1.ipynb` a `exemplo3.ipynb`.
2. Em seguida, resolva os exercícios em `exerciciosGabrielDefende.ipynb`.
3. O arquivo `exemplo1.py` pode ser executado diretamente com `python exemplo1.py`.
