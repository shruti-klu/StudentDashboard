import json
from collections import Counter
from dataclasses import dataclass, asdict
from datetime import date
from pathlib import Path

import numpy as np
import pandas as pd

FILE = Path("listening_history.json")


# CO-1: data model, cleaning and calculations
@dataclass
class ListeningRecord:
    date: str
    track: str
    artist: str
    genre: str
    duration_seconds: int
    play_count: int


def clean_records(records):
    return [r for r in records
            if r.track and r.artist and r.genre
            and r.duration_seconds > 0 and r.play_count > 0]


def totals(records, key):
    result = Counter()
    for r in records:
        result[key(r)] += r.play_count
    return result


def top_artists(records, n=3):
    return totals(records, lambda r: r.artist).most_common(n)


def genre_share(records):
    counts = totals(records, lambda r: r.genre)
    total = sum(counts.values())
    return {g: round(c * 100 / total, 1) for g, c in counts.most_common()}


def total_listening_hours(records):
    return sum(r.duration_seconds * r.play_count for r in records) / 3600


def monthly_trend(records):
    return dict(sorted(totals(records, lambda r: r.date[:7]).items()))


# CO-2: input, validation and file handling
def load():
    if not FILE.exists():
        return []
    with open(FILE, encoding="utf-8") as f:
        return [ListeningRecord(**row) for row in json.load(f)]


def save(records):
    with open(FILE, "w", encoding="utf-8") as f:
        json.dump([asdict(r) for r in records], f, indent=4)


def ask_text(label):
    while True:
        value = input(f"{label}: ").strip()
        if value:
            return value
        print("This field cannot be empty.")


def ask_number(label):
    while True:
        value = ask_text(label)
        if value.isdecimal() and int(value) > 0:
            return int(value)
        print("Please enter a number greater than 0.")


def new_record():
    return ListeningRecord(str(date.today()), ask_text("Track"),
                           ask_text("Artist"), ask_text("Genre"),
                           ask_number("Duration (seconds)"),
                           ask_number("Play count"))


def show(records):
    if not records:
        print("No records found.")
    for r in records:
        print(f"{r.date} | {r.track} | {r.artist} | {r.genre} | "
              f"{r.duration_seconds} sec | {r.play_count} plays")


# CO-3: pandas analysis
def pandas_analysis():
    if not load():
        print("Add some records first.")
        return
    df = pd.read_json(FILE, convert_dates=False)
    print("\nMissing values:")
    print(df.isnull().sum())
    df = df.drop_duplicates().copy()
    for col in ["duration_seconds", "play_count"]:
        df[col] = df[col].fillna(df[col].mean())
    for col in ["track", "artist", "genre"]:
        df[col] = df[col].fillna(df[col].mode()[0])
    artists = df.groupby("artist")["play_count"].sum()
    genres = df.groupby("genre")["play_count"].sum()
    hours = np.sum(df["duration_seconds"] * df["play_count"]) / 3600
    print("\nTop artists:")
    print(artists.sort_values(ascending=False).head(3).to_string())
    print("\nGenre share (%):")
    print((genres * 100 / genres.sum()).round(1).to_string())
    print(f"\nTotal listening hours: {hours:.2f}")


def main():
    records = load()
    while True:
        print("\n1. Add  2. View  3. Search  4. Update  "
              "5. Analysis  6. Pandas Analysis  7. Exit")
        choice = input("Enter your choice: ").strip()
        if choice == "1":
            records.append(new_record())
            save(records)
            print("Record saved.")
        elif choice == "2":
            show(records)
        elif choice == "3":
            word = ask_text("Track name to search").lower()
            show([r for r in records if word in r.track.lower()])
        elif choice == "4":
            word = ask_text("Exact track name to update").lower()
            found = [r for r in records if r.track.lower() == word]
            if found:
                found[0].play_count = ask_number("New play count")
                save(records)
                print("Record updated.")
            else:
                print("No records found.")
        elif choice == "5":
            data = clean_records(records)
            if not data:
                print("No records found.")
                continue
            print("Top artists:", top_artists(data))
            print("Genre share (%):", genre_share(data))
            print(f"Total hours: {total_listening_hours(data):.2f}")
            print("Monthly trend:", monthly_trend(data))
        elif choice == "6":
            pandas_analysis()
        elif choice == "7":
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()