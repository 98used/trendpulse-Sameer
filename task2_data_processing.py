import pandas as pd
import os


input_file = "data/trends_20260414.json"

if not os.path.exists(input_file):
    print(f"File not found: {input_file}")
    exit()

df = pd.read_json(input_file)

print(f"Loaded {len(df)} stories from {input_file}\n")
df = df.drop_duplicates(subset="post_id")
print(f"after removing duplicates: {len(df)}")

df = df.dropna(subset=["post_id", "title", "score"])
print(f"after removing nulls: {len(df)}")

df["score"] = pd.to_numeric(df["score"], errors="coerce").fillna(0).astype(int)
df["num_comments"] = pd.to_numeric(df["num_comments"], errors="coerce").fillna(0).astype(int)

df = df[df["score"] >= 5]
print(f"after removing low scores: {len(df)}")

df["title"] = df["title"].str.strip()


output_file = "data/trends_clean.csv"
df.to_csv(output_file, index=False)
print(f"\nsaved {len(df)} rows to {output_file}\n")

print("stories count:")
print(df["category"].value_counts())