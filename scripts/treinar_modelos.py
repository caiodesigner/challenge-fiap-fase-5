"""Comparação didática: desenvolvimento em 2023 e avaliação temporal em 2024."""

import json
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, average_precision_score, confusion_matrix, f1_score, precision_score, recall_score, roc_auc_score
from sklearn.model_selection import StratifiedKFold, cross_validate
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

ROOT = Path(__file__).resolve().parents[1]
TARGET = "uti_posterior"


def metricas(y, predicted, probability):
    tn, fp, fn, tp = confusion_matrix(y, predicted, labels=[0, 1]).ravel()
    return {"accuracy": accuracy_score(y, predicted), "precision": precision_score(y, predicted, zero_division=0),
            "recall": recall_score(y, predicted, zero_division=0), "f1": f1_score(y, predicted, zero_division=0),
            "roc_auc": roc_auc_score(y, probability), "average_precision": average_precision_score(y, probability),
            "tn": int(tn), "fp": int(fp), "fn": int(fn), "tp": int(tp)}


def main():
    train = pd.read_csv(ROOT / "dados/preparados/treino_2023.csv")
    test = pd.read_csv(ROOT / "dados/preparados/teste_2024.csv")
    features = list(train.drop(columns=TARGET).columns)
    if list(test.drop(columns=TARGET).columns) != features:
        raise ValueError("As colunas de desenvolvimento e teste não coincidem.")
    x, y = train[features], train[TARGET]
    xt, yt = test[features], test[TARGET]
    categorical = [name for name in features if name != "idade"]
    def pipeline(model):
        prep = ColumnTransformer([
            ("idade", Pipeline([("imputar", SimpleImputer(strategy="median", add_indicator=True)), ("escalar", StandardScaler())]), ["idade"]),
            ("categorias", Pipeline([("imputar", SimpleImputer(strategy="constant", fill_value=-1)), ("codificar", OneHotEncoder(handle_unknown="ignore"))]), categorical),
        ])
        return Pipeline([("preparar", prep), ("modelo", model)])

    models = {
        "regressao_logistica": pipeline(LogisticRegression(class_weight="balanced", max_iter=2000, random_state=42)),
        "floresta_aleatoria": pipeline(RandomForestClassifier(n_estimators=300, min_samples_leaf=5, class_weight="balanced", random_state=42, n_jobs=1)),
    }
    folds = StratifiedKFold(n_splits=4, shuffle=True, random_state=42)
    scoring = {"recall": "recall", "precision": "precision", "f1": "f1", "average_precision": "average_precision"}
    results = {}
    for name, model in models.items():
        cv = cross_validate(model, x, y, cv=folds, scoring=scoring, error_score="raise")
        results[name] = {"validacao_2023": {k: {"media": float(np.mean(cv[f'test_{k}'])), "desvio": float(np.std(cv[f'test_{k}']))} for k in scoring}}
    # Seleção pré-definida: recall médio no desenvolvimento; teste não participa.
    selected = max(results, key=lambda n: results[n]["validacao_2023"]["recall"]["media"])
    for name, model in models.items():
        model.fit(x, y)
        results[name]["teste_2024"] = metricas(yt, model.predict(xt), model.predict_proba(xt)[:, 1])
    output = ROOT / "artefatos"
    output.mkdir(exist_ok=True)
    joblib.dump(models[selected], output / "modelo_experimental.joblib")
    report = {"selecionado_por_recall_cv": selected, "limiar": 0.5, "resultados": results}
    (output / "metricas.json").write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
