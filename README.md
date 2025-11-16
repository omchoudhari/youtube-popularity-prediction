# 📊 YouTube Video Popularity Prediction (Linear Regression)

This project predicts the **popularity of YouTube videos** using **Linear Regression from scratch**  
(without using scikit-learn).  

The dataset used is the **Trending YouTube Videos** dataset from Kaggle  
(focused on *India's trending videos* — `INvideos.csv`).

---

## 🚀 Project Goals

- Use real-world YouTube trending data  
- Build Linear Regression **without sklearn** (using only NumPy & Pandas)  
- Predict **likes** based on **views**  
- Understand the relationship between video performance metrics  
- Create a clean, simple ML project for learning & LinkedIn posting

---

## 🗂 Dataset

Dataset from Kaggle: **Trending YouTube Video Statistics**  
Contains daily trending videos from multiple countries.

For this project, we used: data/INvideos.csv


Important columns:
- `views`
- `likes`
- `comment_count`
- `category_id`
- `tags`
- `title`
- `description`

---

## 🔧 Tech Stack

- Python  
- Pandas  
- NumPy  
- Matplotlib (optional for plots)

No scikit-learn is used — Linear Regression is implemented manually.

---

## 📘 Linear Regression (From Scratch)

We compute:

- Slope (m)  
- Intercept (b)  

Using the mathematical formulas:

m = Σ((x - mean(x)) * (y - mean(y))) / Σ((x - mean(x))²)
b = mean(y) - m * mean(x)


Then we use:

y_pred = m * x + b


to predict likes based on views.

---

## 📝 How to Run

1. Clone the repo  
2. Extract Kaggle ZIP → place `INvideos.csv` inside `data/`  
3. Run the script: python youtube_lr.py


You will get outputs like:
- Slope (m)
- Intercept (b)
- Predicted likes for any input views

---

## 📈 Example Result

If a video has **100,000 views**, the model predicts approximately:

Predicted Likes: 4,200 (example)


(Your value will vary based on dataset cleaning)

---

## 📌 Improvements to Try

- Add `comment_count` as a feature  
- Apply multiple linear regression  
- Predict popularity score instead of only likes  
- Visualize regression line  
- Clean category data  
- Use log transformation for skewed features  
- Try polynomial regression  

---

## 🤝 Contribution

Pull requests are welcome.  
This project is created for learning, practicing ML, and sharing knowledge on LinkedIn.

---

## ⭐ Acknowledgements

Dataset: Kaggle – Trending YouTube Video Statistics  
Inspired by real-world data understanding and ML learning journey.

Dataset is not uploaded due to size limit.
Download it from Kaggle:
Trending YouTube Dataset → INvideos.csv
