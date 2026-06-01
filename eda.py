import pandas as pd
import matplotlib.pyplot as plt

# Load dataset
df = pd.read_csv("../dataset/netflix_cleaned.csv")

print(df.head())
print(df.info())
print(df.describe())

# Movies vs TV Shows
df['type'].value_counts().plot(kind='bar')
plt.title("Movies vs TV Shows")
plt.savefig("../visualizations/type_distribution.png")
plt.show()

# Top 10 Countries
df['country'].value_counts().head(10).plot(kind='bar')
plt.title("Top 10 Countries")
plt.savefig("../visualizations/top_countries.png")
plt.show()

# Release Year Distribution
df['release_year'].hist(bins=20)
plt.title("Release Year Distribution")
plt.savefig("../visualizations/release_year.png")
plt.show()