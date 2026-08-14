import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("TSLA.csv")

print("1. Shape")
print(df.shape)

print("\n2. First 5 rows")
print(df.head())

print("\nLast 10 rows")
print(df.tail(10))

print("\n3. Data Types")
for column in df.columns:
    print(column, "-", df[column].dtype)

print("\n4. Maximum Values")
for column in df.select_dtypes(include=np.number).columns:
    print(column, "-", df[column].max())

print("\nMinimum Values")
for column in df.select_dtypes(include=np.number).columns:
    print(column, "-", df[column].min())

print("\n5. Missing Values")
for column in df.columns:
    print(column, "-", df[column].isnull().sum())

missing = df.isnull().sum()

plt.figure(figsize=(10, 5))
sns.barplot(x=missing.index, y=missing.values)
plt.title("Missing Values")
plt.xlabel("Attributes")
plt.ylabel("Count")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

numeric_columns = df.select_dtypes(include=np.number).columns

print("\n7. Mean")
for column in numeric_columns:
    print(column, "-", df[column].mean())

print("\nStandard Deviation")
for column in numeric_columns:
    print(column, "-", df[column].std())

print("\nMedian")
for column in numeric_columns:
    print(column, "-", df[column].median())

plt.figure(figsize=(10, 6))
sns.heatmap(df[numeric_columns].corr(), annot=True, cmap="coolwarm")
plt.title("Correlation Matrix")
plt.tight_layout()
plt.show()

df["Date"] = pd.to_datetime(df["Date"])

print("\n10. Date and Open where High > 450")
result10 = df[df["High"] > 450][["Date", "Open"]]
print(result10)

print("\n11. Top 10 values with respect to Close")
result11 = df.nlargest(10, "Close")[["Date", "High", "Close"]]
print(result11)

print("\n12. Bottom 10 values with respect to Open")
result12 = df.nsmallest(10, "Open")[["Date", "Low", "Open"]]
print(result12)

plt.figure(figsize=(12, 6))
sns.lineplot(x="Date", y="High", data=result11)
plt.title("Date vs High")
plt.xlabel("Date")
plt.ylabel("High")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

plt.figure(figsize=(12, 6))
sns.lineplot(x="Date", y="Low", data=result12)
plt.title("Date vs Low")
plt.xlabel("Date")
plt.ylabel("Low")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()

result15 = df[
    (df["Volume"] >= 1000000) &
    (df["Volume"] <= 1500000)
][["Date", "Volume"]]

print("\n15. Volume between 1000000 and 1500000")
print(result15)

plt.figure(figsize=(14, 6))
sns.barplot(x="Date", y="Volume", data=result15)
plt.title("Date vs Volume")
plt.xlabel("Date")
plt.ylabel("Volume")
plt.xticks(rotation=90)
plt.tight_layout()
plt.show()

print("\n17. Open equals Close")
result17 = df[df["Open"] == df["Close"]][["Date", "High", "Low"]]
print(result17)

for column in ["Open", "High", "Low", "Close", "Volume"]:
    plt.figure(figsize=(8, 5))
    sns.histplot(df[column], bins=30)
    plt.title("Distribution of " + column)
    plt.xlabel(column)
    plt.ylabel("Frequency")
    plt.tight_layout()
    plt.show()

plt.figure(figsize=(8, 5))
sns.scatterplot(x="Open", y="Close", data=df)
plt.title("Open vs Close")
plt.tight_layout()
plt.show()

plt.figure(figsize=(8, 5))
sns.scatterplot(x="High", y="Low", data=df)
plt.title("High vs Low")
plt.tight_layout()
plt.show()

plt.figure(figsize=(8, 5))
sns.scatterplot(x="Volume", y="Adj Close", data=df)
plt.title("Volume vs Adj Close")
plt.tight_layout()
plt.show()
