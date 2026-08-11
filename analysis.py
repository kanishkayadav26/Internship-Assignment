import pandas as pd

import os

current_dir = os.path.dirname(os.path.abspath(__file__))
csv_file = os.path.join(current_dir, "students.csv")

df = pd.read_csv(csv_file)

print(df)
df["Average"] = df[["Maths", "Science", "English"]].mean(axis=1)

print("\nAverage Marks")
print(df[["Name", "Average"]])

topper = df.loc[df["Average"].idxmax()]

print("\nTop Performer")
print(topper)

print("\nSubject-wise Average")

print("Maths:", df["Maths"].mean())
print("Science:", df["Science"].mean())
print("English:", df["English"].mean())

df.to_csv("result_analysis.csv", index=False)

print("\nAnalysis saved to result_analysis.csv")