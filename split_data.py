import pandas as pd
from sklearn.model_selection import train_test_split

file_path = "bank_extracted/bank-full.csv"

df = pd.read_csv(file_path, sep=";")

print("Jumlah seluruh instance (baris):", len(df))
print("Jumlah kolom (atribut + target):", df.shape[1])

train_df, test_df = train_test_split(
    df,
    test_size=0.25,
    random_state=42,
    stratify=df["y"]
)

train_df.to_csv("data_train.csv", index=False)
test_df.to_csv("data_test.csv", index=False)

print("Selesai! Tersimpan:")
print("- data_train.csv:", len(train_df), "baris")
print("- data_test.csv :", len(test_df), "baris")