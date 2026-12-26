from urlextract import URLExtract
import pandas as pd
from collections import Counter
import emoji
import seaborn as sns

from pathlib import Path

def most_common_words(selected_user, df):
    stop_words_path = Path(__file__).resolve().parent / "stop_hinglish.txt"

    with open(stop_words_path, "r", encoding="utf-8") as f:
        stop_words = set(f.read().split())

def fetch_stats(selected_user,df):

    if selected_user != "Overall":
        # fetch number of messages
        df = df[df["user"] == selected_user]
    num_messages = df.shape[0]

        # calculate number of words
    words = []
    for message in df["messages"]:
        words.extend(message.split())

    num_media_messages = df[df["messages"] == "<Media omitted>\n"].shape[0]

    links = []
    extractor = URLExtract()
    for messages in df["messages"]:
        links.extend(extractor.find_urls(messages))
    return num_messages, len(words), num_media_messages, len(links)

def most_busy_user(df):
    x = df["user"].value_counts().head(5)
    new_df = round(df["user"].value_counts() / df.shape[0] * 100).reset_index().rename(columns={"index": "name", "user": "percent"})
    return x, new_df

def most_common_words(selected_user,df):

    f=open("stop_hinglish.txt","r")
    stop_words = f.read()


    if selected_user != "Overall":
        # fetch number of messages
        df = df[df["user"] == selected_user]
    temp = df[df["user"] != "Group notification"]
    temp = temp[temp["messages"] != "<Media omitted>"]
    maxusedwords = []
    for message in temp["messages"]:
        for word in message.lower().split():
            word = word.strip(".,!?:;\"'()*")
            if word and word not in stop_words:
                maxusedwords.append(word)

    most_common_df = pd.DataFrame(Counter(maxusedwords).most_common(25),
                                  columns=["Word", "Count"] )

    return most_common_df


def emoji_helper(selected_user,df):
    if selected_user != "Overall":
        # fetch number of messages
        df = df[df["user"] == selected_user]

    emojis = []

    for message in df["messages"]:
        emojis.extend([C for C in message if C in emoji.EMOJI_DATA])
    emojis_df = pd.DataFrame(Counter(emojis).most_common(len(Counter(emojis))),columns=["Emojis", "Count"])


    return emojis_df

def monthly_timeline(selected_user,df):
    if selected_user != "Overall":
        df = df[df["user"] == selected_user]

    timeline = df.groupby(["Year", "Month_number", "Month"]).count()["messages"].reset_index()
    time = []

    for i in range(timeline.shape[0]):
        time.append(timeline["Month"][i] + "-" + str(timeline["Year"][i]))

    timeline["Time"] = time

    return timeline

def daily_timeline(selected_user,df):
    if selected_user != "Overall":
        df = df[df["user"] == selected_user]

    daily_timeline = df.groupby("only_date").count()["messages"].reset_index()


    return daily_timeline

def week_activity_map(selected_user,df):
    if selected_user != "Overall":
        df = df[df["user"] == selected_user]

    return df["day_name"].value_counts()

def month_activity_map(selected_user,df):
    if selected_user != "Overall":
        df = df[df["user"] == selected_user]

    return df["Month"].value_counts()

def activity_heatmap(selected_user,df):
    if selected_user != "Overall":
        df = df[df["user"] == selected_user]

    user_heatmap = df.pivot_table(index="day_name", columns="period", values="messages", aggfunc="count").fillna(0)

    return user_heatmap
























