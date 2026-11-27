"""Decomposição individual da regressão logística experimental em log-odds."""

import argparse
import json
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression

ROOT = Path(__file__).resolve().parents[1]
MODEL_PATH = ROOT / "artefatos" / "modelo_experimental.joblib"


def explicar(modelo, dados):
    """Aceita um dicionário com exatamente os atributos do pipeline treinado."""
    prep = modelo.named_steps["preparar"]
    classifier = modelo.named_steps["modelo"]
    if not isinstance(classifier, LogisticRegression) or list(classifier.classes_) != [0, 1]:
        raise ValueError("A explicação exige a regressão logística binária com classes 0 e 1.")
    features = list(prep.feature_names_in_)
    if set(dados) != set(features):
        raise ValueError(f"Informe exatamente os campos: {', '.join(features)}")
    idade = dados["idade"]
    if idade is not None and (isinstance(idade, bool) or not isinstance(idade, (int, float)) or not np.isfinite(idade) or not 10 <= idade <= 59):
        raise ValueError("Idade deve estar entre 10 e 59 anos ou ser null.")
    for nome in features:
        if nome == "idade":
            continue
        valor = dados[nome]
        validos = (1, 2, 3, 4) if nome == "trimestre" else (1, 2)
        if isinstance(valor, bool) or (valor is not None and valor not in validos):
            raise ValueError(f"Valor inválido para {nome}; use {validos} ou null.")
    row = pd.DataFrame([{k: np.nan if dados[k] is None else dados[k] for k in features}], columns=features)
    transformed = prep.transform(row)
    array = transformed.toarray()[0] if hasattr(transformed, "toarray") else np.asarray(transformed)[0]
    contributions = array * classifier.coef_[0]
    names = list(prep.get_feature_names_out())
    grouped = {name: 0.0 for name in features}
    categorical = [name for name in features if name != "idade"]
    for index, name in enumerate(names):
        if name.startswith("idade__"):
            grouped["idade"] += float(contributions[index])
    encoder = prep.named_transformers_["categorias"].named_steps["codificar"]
    offset = prep.output_indices_["categorias"].start
    for feature, categories in zip(categorical, encoder.categories_):
        grouped[feature] = float(contributions[offset:offset + len(categories)].sum())
        offset += len(categories)
    intercept = float(classifier.intercept_[0])
    reconstructed = intercept + sum(grouped.values())
    actual = float(modelo.decision_function(row)[0])
    if not np.isclose(reconstructed, actual, rtol=1e-10, atol=1e-10):
        raise RuntimeError("A decomposição não corresponde à saída do modelo.")
    probability = float(modelo.predict_proba(row)[0, 1])
    return {
        "aviso": "Demonstração experimental; não usar para decisões de atendimento.",
        "escore_modelo": probability,
        "limiar": 0.5,
        "classe_modelo": int(modelo.predict(row)[0]),
        "intercepto_log_odds": intercept,
        "log_odds": actual,
        "contribuicoes_log_odds": [
            {"atributo": name, "valor": dados[name], "contribuicao": value}
            for name, value in sorted(grouped.items(), key=lambda item: abs(item[1]), reverse=True)
        ],
    }


def main():
    parser = argparse.ArgumentParser(description="Explica uma entrada JSON da regressão experimental.")
    parser.add_argument("entrada", type=Path, help="Arquivo JSON com todos os atributos; use null para ausentes.")
    args = parser.parse_args()
    data = json.loads(args.entrada.read_text(encoding="utf-8"))
    model = joblib.load(MODEL_PATH)
    print(json.dumps(explicar(model, data), ensure_ascii=False, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
