import joblib
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report
from sklearn.pipeline import Pipeline

from preprocess import build_preprocessor, load_split_data


def main():
    X_train, _, y_train, _ = load_split_data()
    preprocessor = build_preprocessor(X_train)

    model = Pipeline(
        steps=[
            ("prep", preprocessor),
            ("clf", LogisticRegression(max_iter=1000, random_state=42)),
        ]
    )

    model.fit(X_train, y_train)

    train_pred = model.predict(X_train)
    train_acc = accuracy_score(y_train, train_pred)

    print("5 prediksi pertama (data train):", train_pred[:5])
    print(f"Akurasi data train: {train_acc:.4f}")
    print("\nLaporan klasifikasi (data train):")
    print(classification_report(y_train, train_pred, target_names=["no (0)", "yes (1)"]))

    joblib.dump(model, "model_bank.joblib")
    print("Model tersimpan ke model_bank.joblib")


if __name__ == "__main__":
    main()