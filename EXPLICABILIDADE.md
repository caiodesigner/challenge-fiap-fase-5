# Explicação individual do modelo

A regressão logística experimental oferece uma decomposição exata da sua saída: o intercepto mais a soma das contribuições individuais resulta no logaritmo das chances (*log-odds*) calculado pelo modelo. Para cada entrada, [scripts/explicar_predicao.py](scripts/explicar_predicao.py) retorna o escore do modelo, a classe no limiar 0,5 e as contribuições agrupadas por atributo, ordenadas pelo tamanho absoluto.

Contribuição positiva aumenta o log-odds em relação ao intercepto; contribuição negativa diminui. Os valores não são variações diretas de probabilidade nem efeitos causais. O intercepto é uma referência matemática da codificação, não o risco de uma pessoa de referência. A idade inclui o efeito da imputação e do indicador de ausência; para variáveis categóricas, cada contribuição representa a categoria informada, inclusive ausência. Uma categoria não observada no treinamento é codificada sem contribuição específica. O escore de um modelo com pesos de classe não deve ser interpretado automaticamente como probabilidade clínica calibrada.

Os sintomas podem ter sido registrados após o início da internação e o modelo não foi validado para uso clínico. A explicação descreve apenas o cálculo de uma predição experimental; não demonstra causalidade nem justifica uma decisão de atendimento. Ver [RESULTADOS-MODELOS.md](RESULTADOS-MODELOS.md).

## Uso

Após preparar os dados e treinar o modelo conforme os documentos das etapas anteriores, crie um JSON com todos os campos abaixo, usando `null` quando uma informação estiver ausente:

```json
{
  "idade": 30,
  "trimestre": 2,
  "febre": 1,
  "tosse": 1,
  "garganta": 2,
  "dispneia": 1,
  "desc_resp": 2,
  "saturacao": 2,
  "diarreia": null,
  "vomito": 2,
  "dor_abd": 2,
  "fadiga": 1
}
```

Nos sintomas, `1` significa sim e `2` não; em `saturacao`, a pergunta é se a saturação foi registrada abaixo de 95%, conforme o dicionário da fonte. Para `trimestre`, valores 1 a 3 são os respectivos trimestres e 4 significa trimestre ignorado. Idade aceita valores de 10 a 59 ou `null`, conforme o recorte de preparação.

```bash
.venv/bin/python scripts/explicar_predicao.py caminho/entrada.json
```

A função `explicar(modelo, dados)` também está disponível para integração posterior. Ela verifica que a soma das contribuições e do intercepto reproduz o log-odds calculado pelo pipeline treinado e rejeita valores fora do domínio declarado.
