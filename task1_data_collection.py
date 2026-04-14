import requests
import time
import json
import os
from datetime import datetime


TOP_STORIES_URL = "https://hacker-news.firebaseio.com/v0/topstories.json"
ITEM_URL = "https://hacker-news.firebaseio.com/v0/item/{}.json"

headers = {"User-Agent": "TrendPulse/1.0"}

categories = {
    "technology": ["AI", "software", "tech", "code", "computer", "data", "cloud", "API", "GPU", "LLM"],
    "worldnews": ["war", "government", "country", "president", "election", "climate", "attack", "global"],
    "sports": ["NFL", "NBA", "FIFA", "sport", "game", "team", "player", "league", "championship"],
    "science": ["research", "study", "space", "physics", "biology", "discovery", "NASA", "genome"],
    "entertainment": ["movie", "film", "music", "Netflix", "game", "book", "show", "award", "streaming"]
}

collected_stories = []
category_counts = {cat: 0 for cat in categories}

def get_timestamp():
    return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

try:
    response = requests.get(TOP_STORIES_URL, headers=headers)
    response.raise_for_status()
    top_story_ids = response.json()[:500]
except Exception as e:
    print(f"Failed to fetch top stories: {e}")
    top_story_ids = []

def assign_category(title):
    title_lower = title.lower()
    for category, keywords in categories.items():
        for keyword in keywords:
            if keyword.lower() in title_lower:
                return category
    return None

for category in categories:
    print(f"Processing category: {category}")

    for story_id in top_story_ids:
        if category_counts[category] >= 25:
            break

        try:
            res = requests.get(ITEM_URL.format(story_id), headers=headers)
            res.raise_for_status()
            story = res.json()
        except Exception as e:
            print(f"Failed to fetch story {story_id}: {e}")
            continue

        if not story or "title" not in story:
            continue

        assigned_category = assign_category(story["title"])

        if assigned_category == category:
            collected_stories.append({
                "post_id": story.get("id"),
                "title": story.get("title"),
                "category": assigned_category,
                "score": story.get("score", 0),
                "num_comments": story.get("descendants", 0),
                "author": story.get("by", "unknown"),
                "collected_at": get_timestamp()
            })
            category_counts[category] += 1

    time.sleep(2)

os.makedirs("data", exist_ok=True)

date_str = datetime.now().strftime("%Y%m%d")
file_path = f"data/trends_{date_str}.json"

with open(file_path, "w", encoding="utf-8") as f:
    json.dump(collected_stories, f, indent=4)

print(f"\nCollected {len(collected_stories)} stories.")
print(f"Saved to {file_path}")