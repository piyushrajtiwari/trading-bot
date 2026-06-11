"""
Primetrade.ai Hiring Assignment
Bitcoin Market Sentiment vs Trader Performance Analysis

Author: Your Name
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report, roc_auc_score

# =====================================================
# CONFIGURATION
# =====================================================
TRADES_FILE = "historical_data.csv"
SENTIMENT_FILE = "fear_greed.csv"
OUTPUT_DIR = Path("outputs")
OUTPUT_DIR.mkdir(exist_ok=True)
RANDOM_STATE = 42


# =====================================================
# LOAD DATA
# =====================================================
def load_data():
    trades = pd.read_csv(TRADES_FILE)
    sentiment = pd.read_csv(SENTIMENT_FILE)

    trades.columns = trades.columns.str.strip()
    sentiment.columns = sentiment.columns.str.strip()

    return trades, sentiment


# =====================================================
# PREPROCESSING
# =====================================================
def preprocess_data(trades, sentiment):
    # Convert date columns
    trades["Timestamp IST"] = pd.to_datetime(
        trades["Timestamp IST"],
        format="%d-%m-%Y %H:%M",
        errors="coerce"
    )

    sentiment["Date"] = pd.to_datetime(
        sentiment["Date"],
        errors="coerce"
    )

    trades["Date"] = trades["Timestamp IST"].dt.date
    sentiment["Date"] = sentiment["Date"].dt.date

    # Numeric conversion
    numeric_cols = [
        "Execution Price",
        "Size Tokens",
        "Size USD",
        "Start Position",
        "Closed PnL",
        "Fee"
    ]

    for col in numeric_cols:
        if col in trades.columns:
            trades[col] = pd.to_numeric(trades[col], errors="coerce")

    # Merge datasets
    df = trades.merge(
        sentiment[["Date", "Classification"]],
        on="Date",
        how="left"
    )

    df["Classification"] = df["Classification"].fillna("Unknown")

    # Feature engineering
    df["win"] = (df["Closed PnL"] > 0).astype(int)
    df["loss"] = (df["Closed PnL"] < 0).astype(int)
    df["hour"] = df["Timestamp IST"].dt.hour
    df["trade_value"] = df["Size USD"]

    return df


# =====================================================
# ANALYSIS
# =====================================================
def generate_analysis(df):
    print("\n========== OVERALL PERFORMANCE ==========")

    total_trades = len(df)
    total_pnl = df["Closed PnL"].sum()
    avg_pnl = df["Closed PnL"].mean()
    win_rate = df["win"].mean()

    print("Total Trades:", total_trades)
    print("Total PnL:", round(total_pnl, 2))
    print("Average PnL:", round(avg_pnl, 2))
    print("Win Rate:", round(win_rate * 100, 2), "%")

    # Sentiment Summary
    sentiment_summary = df.groupby("Classification")["Closed PnL"].agg(
        ["count", "mean", "sum", "median"]
    ).round(2)

    print("\n========== PnL BY MARKET SENTIMENT ==========")
    print(sentiment_summary)

    # Buy/Sell Behavior
    side_summary = pd.crosstab(df["Classification"], df["Side"])

    print("\n========== BUY / SELL BEHAVIOR ==========")
    print(side_summary)

    # Best sentiment condition
    best_sentiment = sentiment_summary["mean"].idxmax()
    print("\nBest Avg Profit Sentiment:", best_sentiment)

    # Save files
    sentiment_summary.to_csv(OUTPUT_DIR / "sentiment_summary.csv")
    side_summary.to_csv(OUTPUT_DIR / "side_summary.csv")


# =====================================================
# VISUALIZATIONS
# =====================================================
def create_visuals(df):
    sns.set_theme(style="whitegrid")

    # PnL Distribution
    plt.figure(figsize=(10, 5))
    sns.boxplot(data=df, x="Classification", y="Closed PnL")
    plt.title("PnL Distribution by Market Sentiment")
    plt.xticks(rotation=25)
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "pnl_distribution.png", dpi=220)
    plt.close()

    # Average PnL
    plt.figure(figsize=(10, 5))
    df.groupby("Classification")["Closed PnL"].mean().sort_values().plot(kind="bar")
    plt.title("Average PnL by Sentiment")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "avg_pnl_sentiment.png", dpi=220)
    plt.close()

    # Buy/Sell Count
    plt.figure(figsize=(10, 5))
    sns.countplot(data=df, x="Classification", hue="Side")
    plt.title("Trader Direction by Sentiment")
    plt.xticks(rotation=25)
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "buy_sell_behavior.png", dpi=220)
    plt.close()

    # Trade Volume
    plt.figure(figsize=(10, 5))
    df.groupby("Classification")["Size USD"].sum().sort_values().plot(kind="bar")
    plt.title("Trading Volume by Sentiment")
    plt.tight_layout()
    plt.savefig(OUTPUT_DIR / "volume_by_sentiment.png", dpi=220)
    plt.close()


# =====================================================
# MACHINE LEARNING
# Predict Winning Trades
# =====================================================
def train_model(df):
    features = [
        "Classification",
        "Side",
        "Execution Price",
        "Size Tokens",
        "Size USD",
        "Fee",
        "hour"
    ]

    X = df[features]
    y = df["win"]

    cat_cols = ["Classification", "Side"]
    num_cols = [col for col in features if col not in cat_cols]

    preprocessor = ColumnTransformer([
        (
            "num",
            Pipeline([
                ("imputer", SimpleImputer(strategy="median")),
                ("scaler", StandardScaler())
            ]),
            num_cols
        ),
        (
            "cat",
            Pipeline([
                ("imputer", SimpleImputer(strategy="most_frequent")),
                ("encoder", OneHotEncoder(handle_unknown="ignore"))
            ]),
            cat_cols
        )
    ])

    model = Pipeline([
        ("preprocessor", preprocessor),
        ("classifier",
         RandomForestClassifier(
             n_estimators=300,
             random_state=RANDOM_STATE,
             class_weight="balanced"
         ))
    ])

    X_train, X_test, y_train, y_test = train_test_split(
        X, y,
        test_size=0.2,
        random_state=RANDOM_STATE,
        stratify=y
    )

    model.fit(X_train, y_train)

    preds = model.predict(X_test)
    probs = model.predict_proba(X_test)[:, 1]

    print("\n========== MODEL RESULTS ==========")
    print(classification_report(y_test, preds))
    print("ROC AUC Score:", round(roc_auc_score(y_test, probs), 4))


# =====================================================
# BUSINESS INSIGHTS
# =====================================================
def business_insights():
    insights = """
    Key Insights:
    1. Compare whether Fear or Greed days generate higher average profits.
    2. Observe if traders become more aggressive during Greed periods.
    3. Analyze if Fear periods lead to more SELL trades.
    4. Detect which sentiment regime has better win rate.
    5. Use sentiment as an additional feature for smarter trading decisions.
    """

    with open(OUTPUT_DIR / "insights.txt", "w") as f:
        f.write(insights)


# =====================================================
# MAIN
# =====================================================
def main():
    print("Loading datasets...")
    trades, sentiment = load_data()

    print("Preprocessing data...")
    df = preprocess_data(trades, sentiment)

    print("Running analysis...")
    generate_analysis(df)

    print("Creating charts...")
    create_visuals(df)

    print("Training ML model...")
    train_model(df)

    print("Generating insights...")
    business_insights()

    print("\nAssignment completed successfully.")
    print("Check outputs/ folder for all deliverables.")


if __name__ == "__main__":
    main()