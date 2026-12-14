import joblib
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

from preprocess import load_split_data


def main():
    _, X_test, _, y_test = load_split_data()
    model = joblib.load("model_bank.joblib")

    test_pred = model.predict(X_test)
    test_acc = accuracy_score(y_test, test_pred)

    print("10 prediksi pertama (data test):", test_pred[:10])
    print(f"Akurasi data test: {test_acc:.4f}")
    print("\nConfusion Matrix (baris = asli, kolom = prediksi):")
    print(confusion_matrix(y_test, test_pred))
    print("\nLaporan klasifikasi (data test):")
    print(classification_report(y_test, test_pred, target_names=["no (0)", "yes (1)"]))


if __name__ == "__main__":
    main()
