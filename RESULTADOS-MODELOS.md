# Comparação experimental de modelos

## Método

Foram comparadas regressão logística e floresta aleatória, ambas com balanceamento de classes. Os dados de 2023 foram usados para desenvolvimento, com validação cruzada estratificada em quatro partes; os dados de 2024 foram reservados para teste temporal. Os dois modelos e seus parâmetros foram definidos antes do teste, sem ajuste de hiperparâmetros. O limiar padrão é 0,5. Selecionou-se o modelo com maior recall médio na validação de 2023, antes de avaliar 2024.

Idade ausente recebe a mediana e indicador de ausência; variáveis categóricas recebem categoria própria para valores ausentes e codificação por categoria. A idade é padronizada. Todo ajuste de preparação ocorre dentro do pipeline e, na validação cruzada, apenas na parte de treino de cada divisão. O tratamento é aprendido novamente em todos os dados de 2023 antes da avaliação temporal.

O alvo é registro de entrada em UTI em data posterior à internação por SRAG. A coorte, as exclusões e as limitações constam em [PREPARACAO-DADOS.md](PREPARACAO-DADOS.md). O teste inclui 1.358 registros, dos quais 91 são positivos.

## Resultados

| Modelo | Recall médio na validação 2023 | Acurácia 2024 | Precisão 2024 | Recall 2024 | F1 2024 | ROC-AUC 2024 | Precisão média (AP) 2024 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Regressão logística | 0,662 | 0,769 | 0,148 | 0,516 | 0,230 | 0,744 | 0,219 |
| Floresta aleatória | 0,559 | 0,862 | 0,243 | 0,505 | 0,329 | 0,786 | 0,204 |

A regressão logística foi selecionada pelo critério pré-definido de maior recall médio na validação de 2023; trata-se de uma **seleção experimental para comparação**, não de aprovação para uso assistencial. A floresta obteve maior precisão e F1 no teste temporal. A seleção e o limiar não foram otimizados com o teste de 2024.

No teste de 2024, a regressão logística produziu 47 verdadeiros positivos, 44 falsos negativos, 270 falsos positivos e 997 verdadeiros negativos. A floresta produziu 46 verdadeiros positivos, 45 falsos negativos, 143 falsos positivos e 1.124 verdadeiros negativos.

## Interpretação e limites

Recall é relevante porque falsos negativos podem deixar de sinalizar casos que depois tiveram registro de UTI; precisão é relevante porque falsos positivos geram alertas indevidos e podem consumir atenção e recursos. F1 resume esse compromisso; AP ajuda a avaliar a ordenação em classes desbalanceadas. A acurácia isolada pode parecer alta porque apenas 6,7% dos registros de teste são positivos. Um classificador que previsse sempre a classe negativa teria aproximadamente 93,3% de acurácia e recall zero.

O recall de teste da regressão foi 51,6%: 44 dos 91 registros positivos não foram sinalizados. Dos 317 alertas, 47 eram positivos. Esses erros, a incerteza sobre o momento em que os sintomas foram registrados, a exclusão de UTI no mesmo dia, o número pequeno de eventos e a ausência de validação externa impedem interpretar os resultados como capacidade validada de predição clínica. A distribuição e os registros também podem variar entre hospitais e regiões. A divisão por ano não garante pessoas distintas entre os períodos. O desfecho reflete o registro e o acesso à UTI, não uma medida independente de necessidade clínica. O modelo não deve ser utilizado para decisões reais.

## Reprodução

Após preparar os dados conforme [PREPARACAO-DADOS.md](PREPARACAO-DADOS.md):

```bash
.venv/bin/pip install -r requirements-modelos.txt
.venv/bin/python scripts/treinar_modelos.py
```

O script gera `artefatos/metricas.json` e `artefatos/modelo_experimental.joblib` localmente. Os artefatos são ignorados pelo Git; a fonte e os parâmetros estão em [scripts/treinar_modelos.py](scripts/treinar_modelos.py).
