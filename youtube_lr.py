import pandas as pd
import numpy as np

# Load dataset
df = pd.read_csv("data\INvideos.csv")

# Select relevant columns
df = df[['views', 'likes']]

# Remove rows with missing or zero values
df = df[df['views'] > 0]
df = df[df['likes'] > 0]

# Convert to numpy
X = df['views'].values
y = df['likes'].values

# Linear regression formula calculations
# slope (m) and intercept (b)
m = ((X - X.mean()) * (y - y.mean())).sum() / ((X - X.mean())**2).sum()
b = y.mean() - m * X.mean()

print("Slope (m):", m)
print("Intercept (b):", b)

# Prediction example
test_views = 100000  # 1 lakh views
predicted_likes = m * test_views + b
print("Predicted Likes:", predicted_likes)
