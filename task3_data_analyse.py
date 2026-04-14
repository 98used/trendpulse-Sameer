import pandas as pd
import numpy as np
import os


input_file = "data/trends_clean.csv"

if not os.path.exists(input_file):
    print(f"File not found: {input_file}")
    exit()


df = pd.read_csv(input_file)


print(f"load data: {df.shape}\n")


print("First 5 rows:")
print(df.head(), "\n")


avg_score = df["score"].mean()
avg_comments = df["num_comments"].mean()

print(f"avg score   : {avg_score:.2f}")
print(f"avg comments: {avg_comments:.2f}\n")

print("--- munpy starts ---")

scores = df["score"].to_numpy()
comments = df["num_comments"].to_numpy()

mean_score = np.mean(scores)
median_score = np.median(scores)
std_score = np.std(scores)

max_score = np.max(scores)
min_score = np.min(scores)

print(f"mean score   : {mean_score:.2f}")
print(f"median score : {median_score:.2f}")
print(f"standard deviation: {std_score:.2f}")
print(f"maximum score    : {max_score}")
print(f"minimum score    : {min_score}\n")

category_counts = df["category"].value_counts()
top_category = category_counts.idxmax()
top_category_count = category_counts.max()

print(f"max num of stories are  in: {top_category} ({top_category_count} stories)\n")
max_comments_index = np.argmax(comments)
top_story_title = df.iloc[max_comments_index]["title"]
top_story_comments = df.iloc[max_comments_index]["num_comments"]

print(f'most commented : "{top_story_title}" — {top_story_comments} comments\n')

df["engagement"] = df["num_comments"] / (df["score"] + 1)

df["is_popular"] = df["score"] > avg_score

output_file = "data/trends_analysed.csv"

df.to_csv(output_file, index=False)

print(f"saed to {output_file}")