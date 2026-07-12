#!/usr/bin/env python
# coding: utf-8

# In[2]:


import pandas as pd
import matplotlib.pyplot as plt
matches = pd.read_csv("matches.csv")
deliveries = pd.read_csv("deliveries.csv")
print("Matches Shape:", matches.shape)
print("Deliveries Shape:", deliveries.shape)
print("\nMatches Columns")
print(matches.columns)
print("\nDeliveries Columns")
print(deliveries.columns)
print("\nMissing Values")
print(matches.isnull().sum())
top_runs = deliveries.groupby("batter")["batsman_runs"].sum().sort_values(ascending=False).head(10)
print("\nTop Run Scorers")
print(top_runs)
plt.figure(figsize=(10,5))
top_runs.plot(kind='bar')
plt.title("Top 10 Run Scorers")
plt.xlabel("Player")
plt.ylabel("Runs")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
wickets = deliveries[deliveries["is_wicket"] == 1]
top_wickets = wickets.groupby("bowler")["is_wicket"].sum().sort_values(ascending=False).head(10)
print("\nTop Wicket Takers")
print(top_wickets)
plt.figure(figsize=(10,5))
top_wickets.plot(kind='bar')
plt.title("Top 10 Wicket Takers")
plt.xlabel("Bowler")
plt.ylabel("Wickets")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
team_wins = matches["winner"].value_counts()
print("\nTeam Wins")
print(team_wins)
plt.figure(figsize=(10,5))
team_wins.plot(kind='bar')
plt.title("Team Wins")
plt.xlabel("Team")
plt.ylabel("Wins")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
pom = matches["player_of_match"].value_counts().head(10)
plt.figure(figsize=(10,5))
pom.plot(kind='bar')
plt.title("Top Player of the Match")
plt.xlabel("Player")
plt.ylabel("Awards")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
season_runs = matches[["id", "season"]].merge(
    deliveries.groupby("match_id")["total_runs"].sum(),
    left_on="id",
    right_index=True
)
season_total = season_runs.groupby("season")["total_runs"].sum()
plt.figure(figsize=(10,5))
season_total.plot(marker='o')
plt.title("Runs Scored Per Season")
plt.xlabel("Season")
plt.ylabel("Runs")
plt.grid(True)
plt.tight_layout()
plt.show()
batting = deliveries.groupby("batter").agg(
    Runs=("batsman_runs","sum"),
    Balls=("ball","count")
)
batting = batting[batting["Balls"] >= 500]
batting["Strike Rate"] = (batting["Runs"]/batting["Balls"])*100
print("\nTop Strike Rates")
print(batting.sort_values("Strike Rate",ascending=False).head(10))
top_runs.to_csv("Top_Run_Scorers.csv")
top_wickets.to_csv("Top_Wicket_Takers.csv")
team_wins.to_csv("Team_Wins.csv")
print("\nAnalysis Completed Successfully!")


# In[ ]:




