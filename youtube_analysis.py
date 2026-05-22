#*-----------------*--------------------
#    YouTube Data Analysis Project
#*-----------------*--------------------

# Import libraries
import pandas as pd  # for data handling
import numpy as np  # for numerical operations
import matplotlib.pyplot as plt  # for visualization
import sys

sys.stdout.reconfigure(line_buffering=True)

# STEP 1: Load dataset

df = pd.read_csv("Trending videos on youtube dataset.csv")  # load CSV file

# Show first 5 rows
print("First 5 rows of data:")
print(df.head())

# STEP 2: Understand data

print("\nDataset shape (rows, columns):")
print(df.shape)

print("\nDataset info:")
print(df.info())

print("\nBasic statistics:")
print(df.describe())

# STEP 3: Data Cleaning

# Remove duplicate rows
df = df.drop_duplicates()

# Check missing values
print("\nMissing values in each column:")
print(df.isnull().sum())

# Drop rows with missing values (simple beginner method)
df = df.dropna()

# Clean column names (remove spaces, lowercase)
df.columns = df.columns.str.lower().str.strip()

# STEP 4: Fix data types

# Convert publish date to datetime format
df['publishedat'] = pd.to_datetime(df['publishedat'])

# STEP 5: Feature Engineering

# Create engagement score
df['engagement'] = df['likecount'] + df['commentcount']

# Extract day name from date
df['day'] = df['publishedat'].dt.day_name()

# STEP 6: Data Analysis

# Top 10 most viewed videos
print("\nTop 10 most viewed videos:")
print(df[['videotitle', 'viewcount']].sort_values(by='viewcount', ascending=False).head(10))

# Top 10 most liked videos
print("\nTop 10 most liked videos:")
print(df[['videotitle', 'likecount']].sort_values(by='likecount', ascending=False).head(10))

# Top 10 engagement videos
print("\nTop 10 engagement videos:")
print(df[['videotitle', 'engagement']].sort_values(by='engagement', ascending=False).head(10))

# Most active upload days
print("\nUploads by day:")
print(df['day'].value_counts())

# STEP 7: Visualization

# Take top 5 videos by views
top_videos = df.sort_values(by='viewcount', ascending=False).head(5)

# Plot bar chart
plt.bar(top_videos['videotitle'], top_videos['viewcount'])
plt.xlabel('Video Title')
plt.ylabel('View Count')
plt.title('Top 5 Most Viewed Videos')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.savefig('top_videos_chart.png')
plt.close()

print("\n Analysis complete! Chart saved as 'top_videos_chart.png'")

# ANALYSIS COMPLETE 
print("\n" + "="*50)
print(" YouTube Data Analysis Project COMPLETE! ")
print("="*50)
print("\n Analysis Summary:")
print(f"   • Total videos analyzed: {len(df)}")
print(f"   • Total views: {df['viewcount'].sum():,.0f}")
print(f"   • Average views per video: {df['viewcount'].mean():,.0f}")
print(f"   • Total likes: {df['likecount'].sum():,.0f}")
print(f"   • Total engagement: {df['engagement'].sum():,.0f}")
print("\n All tasks completed successfully!")
print("="*50)

# END OF PROJECT

print("\nProject completed successfully!!!")