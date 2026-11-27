# Exploração e preparação — SIVEP-Gripe

O recorte é experimental e não validado para atendimento clínico. Fontes e hashes dos arquivos originais estão em [INVESTIGACAO-SIVEP.md](INVESTIGACAO-SIVEP.md). Os dados brutos nacionais e os arquivos preparados são locais e excluídos do Git.

## Definição exploratória

O alvo candidato é **registro de entrada em UTI em data posterior à internação por SRAG**, entre gestantes hospitalizadas. Selecionamos os códigos de gestação 1–4, sexo feminino e hospitalização informada. Incluímos como positivos registros com data de UTI posterior à data de internação e não posterior à data de evolução; como negativos, registros sem UTI informada, com evolução conhecida e data de evolução não anterior à internação. Ambos exigem evolução conhecida e data de internação. Excluímos identificadores ausentes ou repetidos dentro do ano, UTI no mesmo dia, UTI com data ausente, evolução desconhecida e registros sem data necessária. A divisão temporal provisória usa 2023 para desenvolvimento e 2024 para teste; registros não são necessariamente pessoas únicas entre anos.

O alvo mede internação registrada em UTI, não gravidade clínica independente nem necessidade comprovada de UTI; é influenciado por decisões e acesso a leitos. Excluir UTI no mesmo dia afasta parte dos casos mais graves, introduzindo seleção. Datas só têm resolução diária. Não se comprovou o momento de registro dos sintomas, podendo existir vazamento temporal. Portanto, este recorte não autoriza previsões para orientar atendimento; sua utilidade como problema preditivo permanece pendente.

As entradas candidatas são idade, trimestre e sintomas registrados na ficha. Valores de sintomas 1 e 2 preservam os códigos originais (sim/não); ignorados, ausentes e outros códigos tornam-se vazios, sem presumir ausência do sintoma. Trimestre 4 significa gestação com trimestre ignorado. Idades acima de 59 anos são preservadas como ausentes no recorte por serem suspeitas neste contexto, sem afirmar que todos os casos são inválidos; são 27 em 2023 e 35 em 2024. A ficha registra idade em anos em todo o recorte selecionado. Não são incluídas comorbidades devido ao alto grau de ausência e à necessidade de entender o preenchimento condicional, nem identificadores, datas, intervenções ou desfechos posteriores como entradas. Nenhuma imputação ou ajuste estatístico foi aprendido com o conjunto de teste.

## Resultado da preparação

| Ano | Gestantes hospitalizadas | Recorte final | UTI posterior | Não UTI registrada |
| --- | ---: | ---: | ---: | ---: |
| 2023 | 1.756 | 1.256 | 68 | 1.188 |
| 2024 | 1.884 | 1.358 | 91 | 1.267 |

Esses totais são registros, não pessoas distintas. São classes desbalanceadas e os eventos positivos são poucos. No recorte de 2023, por exemplo, há 232 valores ausentes ou ignorados para saturação e 174 para dispneia; em 2024 são 205 e 145, respectivamente. Contagens de exclusão por motivo podem se sobrepor. O resumo completo é gerado em `dados/preparados/resumo.json`.

## Reprodução local

Com Python 3 e os dois arquivos originais indicados em [FONTES.md](FONTES.md):

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements-dados.txt
.venv/bin/python scripts/preparar_dados.py
```

O script verifica SHA-256, gera CSVs de desenvolvimento e teste e resumo de qualidade. A definição de tratamentos para dados faltantes e transformações deve ser ajustada apenas no desenvolvimento, dentro de cada divisão de validação. Antes de modelar, revisar a coerência clínica, temporalidade dos sintomas e fonte de orientação de SRAG; o conjunto pode servir a uma comparação didática, com limitações explicitadas.
