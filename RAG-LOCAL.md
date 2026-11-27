# Consulta local aos documentos

O fluxo experimental usa LangChain para combinar trechos recuperados e um modelo Ollama local (`qwen2.5:3b`). A recuperação utiliza TF-IDF lexical local sobre trechos extraídos dos três PDFs relacionados em [FONTES.md](FONTES.md), preservando título, número da página do PDF e endereço original. Não é necessário serviço externo de embeddings ou banco vetorial. A ausência de correspondência lexical resulta em resposta de insuficiência; uma correspondência, por si só, não garante pertinência ou correção. A extração de alguns PDFs pode apresentar caracteres incorretos. Os trechos recuperados e a versão preliminar do guia de violência exigem revisão profissional.

Para executar, instale as dependências de dados, modelos e RAG no mesmo ambiente, inicie o Ollama e disponibilize `qwen2.5:3b` localmente:

```bash
.venv/bin/pip install -r requirements-dados.txt -r requirements-modelos.txt -r requirements-rag.txt
.venv/bin/python scripts/rag_local.py 'Como acolher uma mulher em situação de violência?'
```

Opcionalmente, use `--dados-modelo caminho/entrada.json` com o formato de [EXPLICABILIDADE.md](EXPLICABILIDADE.md) para incluir a análise experimental. O arquivo do modelo é gerado pela etapa de treinamento. O fluxo usa o Ollama em `127.0.0.1:11434` e desativa rastreamento LangSmith. Os documentos são lidos do disco; sua extração e indexação ocorrem localmente em cada execução. A instalação dos pacotes e obtenção inicial do modelo requerem acesso às fontes correspondentes, mas a consulta não depende de serviço externo.

A resposta inclui referências numeradas e uma lista das fontes recuperadas com páginas. Se o texto gerado não contiver pelo menos uma referência válida, ele é substituído por uma mensagem de insuficiência. Essa checagem é apenas estrutural: o modelo de linguagem pode errar ou atribuir uma afirmação a uma fonte que não a sustenta. Em um teste com pergunta sintética e análise do modelo, o gerador produziu resposta repetitiva e sem citações; após adicionar a barreira e excluir páginas de capa, a repetição do teste retornou a mensagem de insuficiência e listou páginas do guia. Ainda não foi demonstrada uma resposta satisfatória e fundamentada para esse cenário. Não há garantia de que todas as recomendações do documento estejam atualizadas. A solução é uma demonstração; o modelo de ML não é validado para atendimento, não deve produzir diagnóstico ou decisão automática e não tem escore calibrado como probabilidade clínica.
