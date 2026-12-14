import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler


def load_split_data(train_path="data_train.csv", test_path="data_test.csv"):
    train_df = pd.read_csv(train_path)
    test_df = pd.read_csv(test_path)

    target_map = {"no": 0, "yes": 1}
    y_train = train_df["y"].map(target_map)
    y_test = test_df["y"].map(target_map)

    if y_train.isna().any() or y_test.isna().any():
        raise ValueError("Ada nilai tak terduga pada kolom target 'y'.")

    X_train = train_df.drop(columns=["y"])
    X_test = test_df.drop(columns=["y"])

    return X_train, X_test, y_train, y_test


def build_preprocessor(X_train):
    categorical_cols = X_train.select_dtypes(include=["object", "string"]).columns.tolist()
    numeric_cols = X_train.select_dtypes(exclude=["object", "string"]).columns.tolist()

    preprocessor = ColumnTransformer(
        transformers=[
            ("num", StandardScaler(), numeric_cols),
            ("cat", OneHotEncoder(handle_unknown="ignore"), categorical_cols),
        ]
    )
    return preprocessor