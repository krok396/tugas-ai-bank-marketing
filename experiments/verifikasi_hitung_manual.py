import math
from pathlib import Path

import joblib
import numpy as np
import pandas as pd

EXP_DIR = Path(__file__).resolve().parent
ROOT_DIR = EXP_DIR.parent
SAMPLE_INDEX = 20  # Baris ke-21 pada data_test.csv (index 0-based = 20)


def main():
    test_df = pd.read_csv(ROOT_DIR / "data_test.csv")
    model = joblib.load(ROOT_DIR / "model_bank.joblib")

    sample_row = test_df.iloc[SAMPLE_INDEX]
    X_sample = test_df.drop(columns=["y"]).iloc[[SAMPLE_INDEX]]
    y_actual = sample_row["y"]

    prep = model.named_steps["prep"]
    clf = model.named_steps["clf"]

    num_cols = list(prep.transformers_[0][2])
    cat_cols = list(prep.transformers_[1][2])
    scaler = prep.named_transformers_["num"]
    ohe = prep.named_transformers_["cat"]

    feature_names = list(prep.get_feature_names_out())
    weights = clf.coef_[0]
    bias = float(clf.intercept_[0])
    weight_map = dict(zip(feature_names, weights))

    print(f"=== Sampel Data Test (index={SAMPLE_INDEX}, baris ke-{SAMPLE_INDEX + 1}) ===")
    print(f"Label aktual (y): {y_actual}\n")

    # Langkah 1: Standardisasi fitur numerik
    print("=== Langkah 1: Standardisasi Fitur Numerik (StandardScaler) ===")
    num_contrib_total = 0.0
    print(f"{'Fitur':<10} {'x':>8} {'mean':>10} {'scale':>10} {'x_scaled':>10} {'weight':>10} {'w*x_scaled':>12}")
    for col, mu, sigma in zip(num_cols, scaler.mean_, scaler.scale_):
        x_val = float(sample_row[col])
        x_scaled = (x_val - mu) / sigma
        w = float(weight_map[f"num__{col}"])
        contrib = w * x_scaled
        num_contrib_total += contrib
        print(f"{col:<10} {x_val:>8.0f} {mu:>10.4f} {sigma:>10.4f} {x_scaled:>10.6f} {w:>10.6f} {contrib:>12.6f}")
    print(f"Total kontribusi fitur numerik: {num_contrib_total:.6f}\n")

    # Langkah 2: One-Hot Encoding fitur kategorikal
    print("=== Langkah 2: Pengkodean Fitur Kategorikal (OneHotEncoder, kolom aktif = 1) ===")
    cat_contrib_total = 0.0
    print(f"{'Fitur':<12} {'Kategori Aktif':<15} {'x_ohe':>6} {'weight':>10} {'w*1':>12}")
    for col, cats in zip(cat_cols, ohe.categories_):
        val = str(sample_row[col])
        fname = f"cat__{col}_{val}"
        w = float(weight_map[fname]) if val in cats else 0.0
        cat_contrib_total += w
        print(f"{col:<12} {val:<15} {1:>6d} {w:>10.6f} {w:>12.6f}")
    print(f"Total kontribusi fitur kategorikal: {cat_contrib_total:.6f}\n")

    # Langkah 3: Kombinasi linear z
    z_manual = num_contrib_total + cat_contrib_total + bias
    print("=== Langkah 3: Kombinasi Linear (z = sum(w*x') + b) ===")
    print(f"Kontribusi numerik     : {num_contrib_total:+.6f}")
    print(f"Kontribusi kategorikal : {cat_contrib_total:+.6f}")
    print(f"Bias (intercept b)     : {bias:+.6f}")
    print(f"z (manual)             : {z_manual:+.6f}\n")

    # Langkah 4: Fungsi Sigmoid
    prob_manual = 1.0 / (1.0 + math.exp(-z_manual))
    pred_manual = 1 if prob_manual >= 0.5 else 0
    label_manual = "yes" if pred_manual == 1 else "no"
    print("=== Langkah 4 & 5: Fungsi Sigmoid & Keputusan Kelas ===")
    print(f"sigma(z) manual        : {prob_manual:.6f} ({prob_manual * 100:.2f}%)")
    print(f"Prediksi manual        : {label_manual} ({pred_manual})\n")

    # Verifikasi terhadap model_bank.joblib
    prob_model = float(model.predict_proba(X_sample)[0, 1])
    pred_model = int(model.predict(X_sample)[0])
    diff = abs(prob_manual - prob_model)

    print("=== Verifikasi dengan model_bank.joblib ===")
    print(f"predict_proba() model  : {prob_model:.6f} ({prob_model * 100:.2f}%)")
    print(f"predict() model        : {'yes' if pred_model == 1 else 'no'} ({pred_model})")
    print(f"Selisih absolut        : {diff:.2e}")

    assert pred_manual == pred_model, "Prediksi kelas manual tidak cocok dengan model!"
    assert diff < 1e-12, f"Selisih probabilitas terlalu besar: {diff}"
    print("STATUS: COCOK 100%!")


if __name__ == "__main__":
    main()
