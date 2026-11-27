# Fontes selecionadas

## Dados: SIVEP-Gripe

O [Ministério da Saúde](https://dadosabertos.saude.gov.br/dataset/srag-2019-a-2026) publica registros anonimizados de SRAG, sujeitos a erros de preenchimento. Os arquivos nacionais de 2023 e 2024 foram baixados e são usados localmente; a fonte, os hashes e a análise estão em [INVESTIGACAO-SIVEP.md](INVESTIGACAO-SIVEP.md) e [PREPARACAO-DADOS.md](PREPARACAO-DADOS.md). Para recuperar os originais: [2023](https://s3.sa-east-1.amazonaws.com/ckan.saude.gov.br/SRAG/2023/INFLUD23-23-03-2026.parquet) e [2024](https://s3.sa-east-1.amazonaws.com/ckan.saude.gov.br/SRAG/2024/INFLUD24-23-03-2026.parquet), salvando-os como `dados/originais/sivep-2023.parquet` e `dados/originais/sivep-2024.parquet`. O [dicionário SIVEP](documentos/fontes/dicionario_sivep_gripe.pdf) também está disponível localmente.

## Documentos para RAG

1. **Manual de Gestação de Alto Risco**, Ministério da Saúde, 2022. [Fonte oficial](https://bvsms.saude.gov.br/bvs/publicacoes/manual_gestacao_alto_risco.pdf) · [cópia local](documentos/fontes/manual_gestacao_alto_risco_2022.pdf). Licença CC BY-NC-SA 4.0 com atribuição. SHA-256: `a09c39c0409d86b040f2ef0d424b207b7379b762e7675b09a03be28485802e96`.
2. **Guia Prático de Cuidado à Mulher em Situação de Violência**, Ministério da Saúde, 2025, **versão preliminar**. [Fonte oficial](https://www.gov.br/saude/pt-br/centrais-de-conteudo/publicacoes/guias-e-manuais/2025/guia-pratico-de-cuidado-a-mulher-em-situacao-de-violencia.pdf/view) · [cópia local](documentos/fontes/guia_cuidado_violencia.pdf). Licença CC BY-NC-SA 4.0 com atribuição. Verificar versão final antes da entrega. SHA-256: `d1159d9571a0cf192267255b8c904c9962a5f33a79f3a367cb9a4b89a9cd98c4`.

3. **Nota Técnica nº 11/2026**, Ministério da Saúde. [Fonte oficial](https://www.gov.br/saude/pt-br/centrais-de-conteudo/publicacoes/notas-tecnicas/2026/nota-tecnica-no-11-2026-cgcovid.pdf/view) · [cópia local](documentos/fontes/nota_vigilancia_srag_2026.pdf). Atualiza diretrizes de vigilância de vírus respiratórios e substitui recomendações anteriores do guia de 2024. Não é um protocolo completo de assistência à gestante. SHA-256: `16d23c7916ed53c8b10b5a00a39c1ebd36c2a28df356a4b110ea02b93a44f108`.

As licenças dos dois primeiros documentos restringem o uso comercial e exigem compartilhamento pela mesma licença de adaptações.
