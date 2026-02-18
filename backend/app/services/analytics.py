import duckdb
import pandas as pd


def load_df(path: str) -> pd.DataFrame:
    if path.endswith(".parquet"):
        return duckdb.sql(f"SELECT * FROM read_parquet('{path}')").df()
    return pd.read_csv(path)


def descriptive_stats(df: pd.DataFrame):
    return df.describe(include="all").fillna("").to_dict()


def correlations(df: pd.DataFrame):
    numeric = df.select_dtypes(include=["number"])
    if numeric.empty:
        return {}
    return numeric.corr().fillna(0).to_dict()


def outliers_iqr(df: pd.DataFrame):
    res = {}
    for c in df.select_dtypes(include=["number"]).columns:
        q1, q3 = df[c].quantile(0.25), df[c].quantile(0.75)
        iqr = q3 - q1
        mask = (df[c] < q1 - 1.5 * iqr) | (df[c] > q3 + 1.5 * iqr)
        res[c] = int(mask.sum())
    return res


def survey_summary(df: pd.DataFrame):
    output = {"mcq": {}, "rating": {}, "text": {}}
    for c in df.columns:
        if df[c].dtype == "object":
            if df[c].nunique() < 10:
                output["mcq"][c] = df[c].value_counts().head(10).to_dict()
            else:
                output["text"][c] = {"non_empty": int(df[c].fillna("").str.len().gt(0).sum())}
        elif str(df[c].dtype).startswith(("int", "float")) and df[c].between(1, 5).mean() > 0.8:
            output["rating"][c] = {"avg": float(df[c].mean())}
    return output
