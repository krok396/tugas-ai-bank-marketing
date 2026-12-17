import joblib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from sklearn.metrics import (
    ConfusionMatrixDisplay,
    accuracy_score,
    classification_report,
    confusion_matrix,
    precision_score,
    recall_score,
)

from preprocess import load_split_data


def main():
    _, X_test, _, y_test = load_split_data()
    model = joblib.load("model_bank.joblib")

    test_pred = model.predict(X_test)
    test_proba = model.predict_proba(X_test)[:, 1]

    test_acc = accuracy_score(y_test, test_pred)
    test_prec_yes = precision_score(y_test, test_pred, pos_label=1)
    test_rec_yes = recall_score(y_test, test_pred, pos_label=1)
    test_prec_macro = precision_score(y_test, test_pred, average="macro")
    test_rec_macro = recall_score(y_test, test_pred, average="macro")
    cm = confusion_matrix(y_test, test_pred)

    print("10 prediksi pertama (data test):", test_pred[:10])
    print(f"Akurasi data test      : {test_acc:.4f}")
    print(f"Precision (yes / 1)    : {test_prec_yes:.4f}")
    print(f"Recall (yes / 1)       : {test_rec_yes:.4f}")
    print(f"Precision (macro avg)  : {test_prec_macro:.4f}")
    print(f"Recall (macro avg)     : {test_rec_macro:.4f}")
    print("\nConfusion Matrix (baris = asli, kolom = prediksi):")
    print(cm)
    print("\nLaporan klasifikasi (data test):")
    print(classification_report(y_test, test_pred, target_names=["no (0)", "yes (1)"]))

    # Ekspor seluruh hasil prediksi Data Test tanpa mengubah data_test.csv asli
    hasil_df = pd.read_csv("data_test.csv")
    label_map = {0: "no", 1: "yes"}
    hasil_df["prediksi_kode"] = test_pred
    hasil_df["prediksi_label"] = pd.Series(test_pred).map(label_map).values
    hasil_df["probabilitas_yes"] = test_proba.round(6)
    hasil_df.to_csv("hasil_prediksi_test.csv", index=False)
    print(f"Hasil prediksi tersimpan ke hasil_prediksi_test.csv ({len(hasil_df)} baris)")

    # Simpan visualisasi Confusion Matrix ke PNG
    fig, ax = plt.subplots(figsize=(6, 5))
    disp = ConfusionMatrixDisplay(confusion_matrix=cm, display_labels=["no (0)", "yes (1)"])
    disp.plot(ax=ax, cmap="Blues", values_format="d", colorbar=False)
    ax.set_title("Confusion Matrix — Logistic Regression (Data Test 75:25)", pad=12)
    ax.set_xlabel("Prediksi")
    ax.set_ylabel("Aktual")
    plt.tight_layout()
    plt.savefig("confusion_matrix.png", dpi=200)
    plt.close(fig)
    print("Grafik confusion matrix tersimpan ke confusion_matrix.png")


if __name__ == "__main__":
    main()
