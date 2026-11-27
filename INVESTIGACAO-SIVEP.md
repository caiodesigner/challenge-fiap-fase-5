# Investigação do SIVEP-Gripe

Consulta em 27/11/2026. Objetivo: avaliar dados brasileiros para uma aplicação de apoio ao atendimento de gestantes com síndrome respiratória aguda grave (SRAG). Esta investigação não constitui validação clínica.

## Fonte e acesso

O [Ministério da Saúde](https://dadosabertos.saude.gov.br/dataset/srag-2019-a-2026) disponibiliza microdados de SRAG e informa que são anonimizados e sujeitos a erros de preenchimento. Os arquivos nacionais congelados examinados foram [2023](https://s3.sa-east-1.amazonaws.com/ckan.saude.gov.br/SRAG/2023/INFLUD23-23-03-2026.parquet) e [2024](https://s3.sa-east-1.amazonaws.com/ckan.saude.gov.br/SRAG/2024/INFLUD24-23-03-2026.parquet), ambos com data de extração de 23/03/2026. O download e a leitura local foram bem-sucedidos; as cópias usadas estão temporariamente em `/tmp`, não no repositório.

SHA-256: 2023 `3adfca92884f4b213caaf81b1adf83e18416b19842c273a7e20c4ba9c9440070`; 2024 `015135a33779ce28e2a0c43a83c06b7e76c11144ec47463a54687f8ca5e23f5a`.

## Recorte e resultados exploratórios

O [dicionário SIVEP-Gripe](https://www.cevs.rs.gov.br/upload/arquivos/202506/10100002-dicionario-de-dados-casos-de-sindrome-respiratoria-aguda-grave-hospitalizados.pdf) codifica `CS_GESTANT` como 1–3 para trimestre e 4 para gestação com trimestre ignorado. O recorte abaixo inclui essas quatro categorias; são contagens de registros, não de pessoas distintas. Não foram aplicadas deduplicação nem outras restrições.

| Ano | Registros de gestantes | Internação informada | Cura | Óbito | Óbito por outra causa | Evolução ignorada ou ausente | UTI informada |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 2023 | 1.937 | 1.756 | 1.739 | 32 | 24 | 142 | 317 |
| 2024 | 2.061 | 1.884 | 1.846 | 46 | 22 | 147 | 400 |

Em 2024, entre os 1.884 registros de gestantes com `HOSPITAL=1`, havia 1.706 com cura, 41 com óbito, 22 com óbito por outra causa e 115 com evolução ignorada ou ausente. Os grupos de óbito devem ser definidos separadamente antes de qualquer modelagem; não são intercambiáveis. O baixo número de eventos limita a avaliação de um modelo de mortalidade.

Para os 2.061 registros de gestantes em 2024, valores ausentes em `FEBRE`, `DISPNEIA` e `SATURACAO` somam, respectivamente, 224, 245 e 379; em `DIABETES`, 1.417. Os códigos ignorados são adicionais. Ausência não equivale a resposta negativa. O preenchimento de comorbidades depende da estrutura da ficha e deve ser investigado antes de qualquer transformação.

## Possível aplicação e cuidados metodológicos

A base é adequada para investigar um problema específico: apoio à análise de gestantes **já notificadas com SRAG**, em contexto hospitalar. É mais próxima desse cenário do que a classificação de risco geral da base de Bangladesh ou a prematuridade do SINASC. Não representa todas as gestantes nem casos respiratórios leves.

Um possível alvo é evolução registrada, mas os poucos óbitos tornam incerta a viabilidade estatística. UTI é um possível desfecho alternativo mais frequente, porém também depende de decisões assistenciais e acesso a leitos; `UTI=1` não comprova, por si, que a admissão ocorreu após o momento da predição. Não escolher esse alvo sem verificar a temporalidade. Cura versus óbito, ou outro desfecho, exige definir população, horizonte, critérios de inclusão e exclusão antes de treinar.

Idade, trimestre, sintomas e comorbidades são candidatos a entradas, não variáveis já validadas. A ficha pode ter sido atualizada durante a internação, e não há garantia de que os sintomas e comorbidades correspondam ao momento inicial. Não utilizar evolução, alta, UTI, suporte ventilatório, exames, tratamentos ou outros campos posteriores como preditores de entrada sem comprovação temporal. Avaliar duplicidade, dados ausentes, distribuição por local e período, seleção e desempenho por grupos; reservar avaliação temporal e justificar métricas, especialmente sensibilidade e precisão com eventos raros.

## Parecer

Recomenda-se o SIVEP-Gripe como **candidato** para o cenário de SRAG em gestantes. O acesso local e a existência de dados clínicos e desfechos foram confirmados; a viabilidade de predição no início da internação e de uma avaliação confiável ainda não está demonstrada. A escolha definitiva do desfecho e a mudança do plano dependem dessas verificações. Os documentos de RAG existentes também precisam ser complementados por orientação oficial pertinente à SRAG se esse cenário for adotado.
