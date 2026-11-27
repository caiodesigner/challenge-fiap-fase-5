"""Prepara recorte exploratório SIVEP para pesquisa, sem treinamento de modelos."""

from pathlib import Path
import csv
import hashlib
import json

import duckdb

ROOT = Path(__file__).resolve().parents[1]
SOURCES = {
    2023: "3adfca92884f4b213caaf81b1adf83e18416b19842c273a7e20c4ba9c9440070",
    2024: "015135a33779ce28e2a0c43a83c06b7e76c11144ec47463a54687f8ca5e23f5a",
}
SYMPTOMS = ("FEBRE", "TOSSE", "GARGANTA", "DISPNEIA", "DESC_RESP", "SATURACAO", "DIARREIA", "VOMITO", "DOR_ABD", "FADIGA")


def main():
    output = ROOT / "dados" / "preparados"
    output.mkdir(parents=True, exist_ok=True)
    connection = duckdb.connect()
    results = {}
    for year, expected in SOURCES.items():
        source = ROOT / "dados" / "originais" / f"sivep-{year}.parquet"
        if not source.exists():
            raise SystemExit(f"Arquivo não encontrado: {source}; consulte FONTES.md.")
        digest = hashlib.sha256(source.read_bytes()).hexdigest()
        if digest != expected:
            raise SystemExit(f"SHA-256 inesperado para {source.name}: {digest}")
        connection.from_parquet(str(source)).create_view("fonte", replace=True)
        connection.execute("""CREATE OR REPLACE TEMP VIEW coorte AS
            SELECT *, count(*) OVER (PARTITION BY NU_NOTIFIC) AS repeticoes
            FROM fonte WHERE CS_GESTANT IN (1,2,3,4) AND CS_SEXO='F' AND HOSPITAL='1'""")
        stats = connection.execute("""SELECT count(*), count(*) FILTER (WHERE NU_NOTIFIC IS NULL OR repeticoes > 1),
            count(*) FILTER (WHERE DT_INTERNA IS NULL),
            count(*) FILTER (WHERE UTI='1' AND DT_ENTUTI=DT_INTERNA),
            count(*) FILTER (WHERE UTI='1' AND DT_ENTUTI IS NULL),
            count(*) FILTER (WHERE UTI IS NULL OR UTI NOT IN ('1','2')) FROM coorte""").fetchone()
        fields = ", ".join(f"CASE WHEN {col} IN ('1','2') THEN CAST({col} AS INTEGER) ELSE NULL END AS {col.lower()}" for col in SYMPTOMS)
        query = f"""SELECT CASE WHEN NU_IDADE_N BETWEEN 10 AND 59 THEN CAST(NU_IDADE_N AS INTEGER) ELSE NULL END AS idade,
            CAST(CS_GESTANT AS INTEGER) AS trimestre, {fields},
            CASE WHEN UTI='1' THEN 1 ELSE 0 END AS uti_posterior
            FROM coorte WHERE NU_NOTIFIC IS NOT NULL AND repeticoes=1 AND DT_INTERNA IS NOT NULL
            AND TP_IDADE='3' AND NU_IDADE_N BETWEEN 10 AND 150
            AND ((UTI='1' AND DT_ENTUTI > DT_INTERNA AND DT_ENTUTI <= DT_EVOLUCA AND EVOLUCAO IN ('1','2','3'))
              OR (UTI='2' AND EVOLUCAO IN ('1','2','3') AND DT_EVOLUCA >= DT_INTERNA))"""
        cursor = connection.execute(query)
        rows = cursor.fetchall()
        columns = [col[0] for col in cursor.description]
        with (output / f"{'treino' if year == 2023 else 'teste'}_{year}.csv").open('w', encoding='utf-8', newline='') as f:
            writer = csv.writer(f)
            writer.writerow(columns)
            writer.writerows(rows)
        results[str(year)] = {
            'gestantes_internadas': stats[0], 'identificador_ausente_ou_repetido': stats[1],
            'internacao_sem_data': stats[2], 'uti_mesmo_dia': stats[3],
            'uti_sem_data': stats[4], 'uti_ignorada_ou_ausente': stats[5],
            'selecionados': len(rows), 'uti_posterior': sum(row[-1] for row in rows),
            'valores_ausentes': {col: sum(row[i] is None for row in rows) for i, col in enumerate(columns[:-1])},
        }
    (output / 'resumo.json').write_text(json.dumps(results, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
    print(json.dumps(results, indent=2, ensure_ascii=False))


if __name__ == '__main__':
    main()
