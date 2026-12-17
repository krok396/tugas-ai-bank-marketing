import sys
from pathlib import Path

EXP_DIR = Path(__file__).resolve().parent
ROOT_DIR = EXP_DIR.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, f1_score, precision_score, recall_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline

from preprocess import build_preprocessor

DATA_PATH = ROOT_DIR / "bank_extracted" / "bank-full.csv"
SPLIT_RATIOS = [
    ("75:25", 0.25),
    ("80:20", 0.20),
    ("90:10", 0.10),
]


def load_full_dataset(path=DATA_PATH):
    df = pd.read_csv(path, sep=";")
    y = df["y"].map({"no": 0, "yes": 1})
    if y.isna().any():
        raise ValueError("Ada nilai tak terduga pada kolom target 'y'.")
    X = df.drop(columns=["y"])
    return X, y


def evaluate_model(X_train, X_test, y_train, y_test, clf, label):
    model = Pipeline(
        steps=[
            ("prep", build_preprocessor(X_train)),
            ("clf", clf),
        ]
    )
    model.fit(X_train, y_train)
    y_pred = model.predict(X_test)

    return {
        "Skenario": label,
        "Train": len(X_train),
        "Test": len(X_test),
        "Accuracy": accuracy_score(y_test, y_pred),
        "Precision (yes)": precision_score(y_test, y_pred, pos_label=1),
        "Recall (yes)": recall_score(y_test, y_pred, pos_label=1),
        "F1 (yes)": f1_score(y_test, y_pred, pos_label=1),
        "Precision (macro)": precision_score(y_test, y_pred, average="macro"),
        "Recall (macro)": recall_score(y_test, y_pred, average="macro"),
    }


def evaluate_split(X, y, label, test_size, random_state=42):
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=test_size,
        random_state=random_state,
        stratify=y,
    )
    clf = LogisticRegression(max_iter=1000, random_state=random_state)
    return evaluate_model(X_train, X_test, y_train, y_test, clf, label)


def evaluate_imbalanced_comparison(X, y, test_size=0.25, random_state=42):
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=test_size,
        random_state=random_state,
        stratify=y,
    )

    models = [
        ("LogReg (default)", LogisticRegression(max_iter=1000, random_state=random_state)),
        (
            "LogReg (balanced)",
            LogisticRegression(max_iter=1000, class_weight="balanced", random_state=random_state),
        ),
        (
            "RandomForest (default)",
            RandomForestClassifier(n_estimators=100, random_state=random_state, n_jobs=-1),
        ),
    ]

    return [
        evaluate_model(X_train, X_test, y_train, y_test, clf, name)
        for name, clf in models
    ]


def save_bar_chart(df, label_col, title, output_path):
    metrics = ["Accuracy", "Precision (yes)", "Recall (yes)", "F1 (yes)"]
    labels = df[label_col].tolist()
    x = np.arange(len(labels))
    width = 0.19
    colors = ["#2563eb", "#0891b2", "#f59e0b", "#10b981"]

    fig, ax = plt.subplots(figsize=(9, 5))
    for i, (metric, color) in enumerate(zip(metrics, colors)):
        offset = (i - (len(metrics) - 1) / 2) * width
        bars = ax.bar(x + offset, df[metric], width, label=metric, color=color)
        for bar in bars:
            h = bar.get_height()
            ax.annotate(
                f"{h:.3f}",
                xy=(bar.get_x() + bar.get_width() / 2, h),
                xytext=(0, 3),
                textcoords="offset points",
                ha="center",
                va="bottom",
                fontsize=8,
            )

    ax.set_title(title, fontsize=12, fontweight="bold", pad=12)
    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=10)
    ax.set_ylim(0, 1.08)
    ax.set_ylabel("Skor Metrik")
    ax.grid(axis="y", linestyle="--", alpha=0.4)
    ax.set_axisbelow(True)
    ax.legend(loc="upper right", ncol=2, frameon=True)

    plt.tight_layout()
    plt.savefig(output_path, dpi=200)
    plt.close(fig)


def main():
    X, y = load_full_dataset()
    dist = y.value_counts(normalize=True) * 100
    print(f"Dataset: {DATA_PATH.relative_to(ROOT_DIR)} ({len(X)} baris, {X.shape[1]} fitur)")
    print(f"Distribusi kelas -> no (0): {dist[0]:.2f}% | yes (1): {dist[1]:.2f}%\n")

    split_results = [evaluate_split(X, y, label, test_size) for label, test_size in SPLIT_RATIOS]
    split_df = pd.DataFrame(split_results).rename(columns={"Skenario": "Rasio"})

    print("=== 1. Perbandingan Rasio Split (Logistic Regression Default) ===")
    print(split_df.to_string(index=False, float_format=lambda v: f"{v:.4f}"))

    imb_results = evaluate_imbalanced_comparison(X, y, test_size=0.25)
    imb_df = pd.DataFrame(imb_results).rename(columns={"Skenario": "Model"})

    print("\n=== 2. Uji Efek Imbalanced Dataset & Model Pembanding (Split 75:25) ===")
    print(imb_df.to_string(index=False, float_format=lambda v: f"{v:.4f}"))

    split_csv = EXP_DIR / "hasil_eksperimen_split.csv"
    model_csv = EXP_DIR / "hasil_eksperimen_model.csv"
    split_png = EXP_DIR / "grafik_eksperimen_split.png"
    model_png = EXP_DIR / "grafik_eksperimen_model.png"

    split_df.to_csv(split_csv, index=False, float_format="%.4f")
    imb_df.to_csv(model_csv, index=False, float_format="%.4f")

    save_bar_chart(
        split_df,
        label_col="Rasio",
        title="Perbandingan Performa Logistic Regression Berdasarkan Rasio Split",
        output_path=split_png,
    )
    save_bar_chart(
        imb_df,
        label_col="Model",
        title="Perbandingan Model & Penanganan Imbalanced Dataset (Split 75:25)",
        output_path=model_png,
    )

    print("\nOutput tersimpan di folder experiments/:")
    print(f"- {split_csv.relative_to(ROOT_DIR)}")
    print(f"- {model_csv.relative_to(ROOT_DIR)}")
    print(f"- {split_png.relative_to(ROOT_DIR)}")
    print(f"- {model_png.relative_to(ROOT_DIR)}")


if __name__ == "__main__":
    main()
