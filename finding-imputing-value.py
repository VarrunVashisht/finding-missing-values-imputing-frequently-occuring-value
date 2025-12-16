import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

file_path = "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/n01PQ9pSmiRX6520flujwQ/survey-data.csv"
df = pd.read_csv(file_name)

# Explore dataset
print(df.info())
#print(df.describe())

# Exploring Column wise missing value (in this case 14 column)
print(df.isnull().sum())

# Visualizing Missing value (Heatmap)
missing_percent = df.isnull().mean() * 100
#missing_percent = missing_percent[missing_percent > 0]
plt.figure(figsize=(14, 6))
missing_percent.sort_values(ascending=False).plot(kind='bar', color='steelblue')

plt.ylabel("Percentage of Missing Values")
plt.title("Columns with Missing Values")
plt.xticks(rotation=90, fontsize=9)
plt.tight_layout()
#plt.show()

# Count Missing Rows for a Specific Column RemoteWork
print()
print("Missing RemoteWork values:", df['RemoteWork'].isnull().sum())
most_frequent_employment = df['RemoteWork'].mode()[0]
print("Most Frequent Employment: ", most_frequent_employment)
df['RemoteWork'] = df['RemoteWork'].fillna(most_frequent_employment)
print()
print("Missing RemoteWork values after fill:", df['RemoteWork'].isnull().sum())
print("✅ RemoteWork column cleaned successfully")
