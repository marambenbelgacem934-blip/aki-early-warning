import numpy as np
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import average_precision_score, brier_score_loss, roc_auc_score
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler


def fit_models(X, y, seed=42):
    logit = make_pipeline(SimpleImputer(strategy="median"), StandardScaler(),
                          LogisticRegression(max_iter=1000, class_weight="balanced"))
    gbm = HistGradientBoostingClassifier(max_depth=4, learning_rate=0.08, max_iter=200,
                                         class_weight="balanced", random_state=seed)
    return {"logistic_regression": logit.fit(X, y), "gradient_boosting": gbm.fit(X, y)}


def rule_score(df):
    """Simple clinical baseline: low pressure and low urine output."""
    return ((df["map_mean_6h"] < 65).astype(float) + (df["uo_mean_6h"] < 0.5).astype(float)).to_numpy()


def metrics(y, score, calibrated=True):
    out = {"n_rows": int(len(y)), "prevalence": round(float(np.mean(y)), 4),
           "auprc": round(float(average_precision_score(y, score)), 4),
           "auroc": round(float(roc_auc_score(y, score)), 4)}
    if calibrated:
        out["brier"] = round(float(brier_score_loss(y, score)), 4)
    return out


def bootstrap_ci(y, score, fn=average_precision_score, n=200, seed=0):
    rng = np.random.default_rng(seed)
    y, score = np.asarray(y), np.asarray(score)
    vals = []
    for _ in range(n):
        i = rng.integers(0, len(y), len(y))
        if y[i].min() != y[i].max():
            vals.append(fn(y[i], score[i]))
    return [round(float(np.percentile(vals, 2.5)), 4), round(float(np.percentile(vals, 97.5)), 4)]
