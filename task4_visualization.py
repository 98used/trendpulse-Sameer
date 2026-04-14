import pandas as pd
import matplotlib.pyplot as plt
import os

input_file = "data/trends_analysed.csv"

if not os.path.exists(input_file):
    print(f"File not found: {input_file}")
    exit()

df = pd.read_csv(input_file)

os.makedirs("outputs", exist_ok=True)

def shorten_title(title, max_len=50):
    return title if len(title) <= max_len else title[:47] + "..."


top10 = df.sort_values(by="score", ascending=False).head(10)

top10["short_title"] = top10["title"].apply(shorten_title)

plt.figure(figsize=(10, 6))
plt.barh(top10["short_title"], top10["score"], color="skyblue")
plt.gca().invert_yaxis()  

plt.title("Top 10 Stories by Score")
plt.xlabel("Score")
plt.ylabel("Story Title")

plt.tight_layout()
plt.savefig("outputs/chart1_top_stories.png")
plt.close()

category_counts = df["category"].value_counts()

plt.figure(figsize=(8, 5))
colors = ["red", "blue", "green", "orange", "purple"]

plt.bar(category_counts.index, category_counts.values, color=colors[:len(category_counts)])

plt.title("Stories per Category")
plt.xlabel("Category")
plt.ylabel("Number of Stories")

plt.tight_layout()
plt.savefig("outputs/chart2_categories.png")
plt.close()

plt.figure(figsize=(8, 5))

popular = df[df["is_popular"] == True]
not_popular = df[df["is_popular"] == False]

plt.scatter(popular["score"], popular["num_comments"], color="green", label="Popular", alpha=0.7)
plt.scatter(not_popular["score"], not_popular["num_comments"], color="red", label="Not Popular", alpha=0.7)

plt.title("Score vs Number of Comments")
plt.xlabel("Score")
plt.ylabel("Number of Comments")
plt.legend()

plt.tight_layout()
plt.savefig("outputs/chart3_scatter.png")
plt.close()

fig, axes = plt.subplots(1, 3, figsize=(18, 5))

axes[0].barh(top10["short_title"], top10["score"], color="skyblue")
axes[0].invert_yaxis()
axes[0].set_title("Top Stories")
axes[0].set_xlabel("Score")

axes[1].bar(category_counts.index, category_counts.values, color=colors[:len(category_counts)])
axes[1].set_title("Categories")
axes[1].set_xlabel("Category")
axes[1].set_ylabel("Count")

axes[2].scatter(popular["score"], popular["num_comments"], color="green", label="Popular", alpha=0.7)
axes[2].scatter(not_popular["score"], not_popular["num_comments"], color="red", label="Not Popular", alpha=0.7)
axes[2].set_title("score vs comments")
axes[2].set_xlabel("socre")
axes[2].set_ylabel("comments")
axes[2].legend()

plt.suptitle("TrendPulse Dashboard", fontsize=16)

plt.tight_layout()
plt.savefig("outputs/dashboard.png")
plt.close()


print("Charts saved successfully in outputs/ folder.")