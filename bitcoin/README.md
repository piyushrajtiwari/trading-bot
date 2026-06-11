# Bitcoin Market Sentiment vs Trader Performance Analysis

## 📌 Overview

This project was completed as part of the **Primetrade.ai Hiring Assignment**.

The objective is to analyze the relationship between:

1. **Bitcoin Market Sentiment Dataset**

   * Columns: `Date`, `Classification` (Fear / Greed)

2. **Historical Trader Data from Hyperliquid**

   * Columns include: `Execution Price`, `Size Tokens`, `Size USD`, `Side`, `Timestamp IST`, `Start Position`, `Closed PnL`, `Fee`, etc.

The goal is to uncover patterns between **market sentiment** and **trader profitability / behavior**, then generate actionable insights for smarter trading strategies.

---

## 📂 Project Structure

```bash
project-folder/
│── bitcoin_sentiment_analysis.py
│── historical_data.csv
│── fear_greed.csv
│── requirements.txt
│── README.md
│── outputs/
│   ├── pnl_distribution.png
│   ├── avg_pnl_sentiment.png
│   ├── buy_sell_behavior.png
│   ├── volume_by_sentiment.png
│   ├── sentiment_summary.csv
│   ├── side_summary.csv
│   └── insights.txt
```

---

## ⚙️ Tech Stack

* Python
* Pandas
* NumPy
* Matplotlib
* Seaborn
* Scikit-learn

---

## 🚀 Features

### ✅ Data Preprocessing

* Clean column names
* Parse datetime columns
* Convert numeric columns
* Merge both datasets on date

### ✅ Exploratory Data Analysis

* Total trades
* Total PnL
* Average PnL
* Win rate

### ✅ Sentiment Analysis

* Profitability by Fear / Greed
* Trade volume by sentiment
* Buy/Sell behavior by sentiment

### ✅ Machine Learning

Predict whether a trade will be profitable using:

* Sentiment
* Trade side
* Trade size
* Fees
* Time of trade

**Model Used:** Random Forest Classifier

### ✅ Outputs

Charts, CSV summaries, and insights report.

---

## 📊 Example Business Questions Solved

* Do traders perform better during Fear or Greed?
* Are traders more aggressive during Greed?
* Does Fear increase SELL pressure?
* Which sentiment gives highest win rate?
* Can sentiment help predict profitable trades?

---

## ▶️ How to Run

### 1️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 2️⃣ Add Dataset Files

Place these files in project folder:

* `historical_data.csv`
* `fear_greed.csv`

### 3️⃣ Run Script

```bash
python bitcoin_sentiment_analysis.py
```

---

## 📈 Generated Outputs

Inside `outputs/` folder:

| File Name               | Description                      |
| ----------------------- | -------------------------------- |
| pnl_distribution.png    | Profit distribution by sentiment |
| avg_pnl_sentiment.png   | Average PnL chart                |
| buy_sell_behavior.png   | Buy vs Sell comparison           |
| volume_by_sentiment.png | Trade volume analysis            |
| sentiment_summary.csv   | PnL summary table                |
| side_summary.csv        | Buy/Sell summary                 |
| insights.txt            | Final insights                   |

---

## 🧠 Key Insights

* Sentiment impacts trader behavior.
* Fear periods may trigger more sell-side activity.
* Greed periods may increase trade volume.
* Sentiment can improve trading models when combined with execution data.

---

## 📬 Submission Note

This project is submitted for the **Primetrade.ai Hiring Process**.

**Prepared by:** Piyush Raj Tiwari
