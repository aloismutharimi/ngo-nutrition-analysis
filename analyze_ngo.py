import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np

def create_charts():
    df = pd.read_csv("nutrition_outcomes.csv")
    sns.set_theme(style="whitegrid")

    # =========================================================================
    # Finding 1: Which county performed best?
    # =========================================================================
    county_avg = df.groupby("county")["weight_gain_kg"].mean().sort_values(ascending=False)
    
    plt.figure(figsize=(8, 5))
    sns.barplot(x=county_avg.index, y=county_avg.values, palette="viridis")
    plt.title("Average Weight Gain by County (6 Months)", fontsize=14, fontweight="bold")
    plt.ylabel("Average Weight Gain (kg)", fontsize=12)
    plt.xlabel("County", fontsize=12)
    plt.savefig("chart1_county_performance.png", dpi=300, bbox_inches="tight")
    plt.close()

    # =========================================================================
    # Finding 2: Does attendance correlate with outcomes?
    # =========================================================================
    plt.figure(figsize=(8, 5))
    sns.scatterplot(data=df, x="sessions_attended", y="weight_gain_kg", alpha=0.6, color="#2E75B6")
    
    # Add a trend line
    sns.regplot(data=df, x="sessions_attended", y="weight_gain_kg", scatter=False, color="red")
    
    plt.title("Weight Gain vs. Number of Sessions Attended", fontsize=14, fontweight="bold")
    plt.xlabel("Sessions Attended (out of 24)", fontsize=12)
    plt.ylabel("Weight Gain (kg)", fontsize=12)
    plt.savefig("chart2_attendance_outcomes.png", dpi=300, bbox_inches="tight")
    plt.close()

    # =========================================================================
    # Finding 3: Age group differences
    # =========================================================================
    age_avg = df.groupby("age_group")["weight_gain_kg"].mean().sort_values(ascending=False)
    
    plt.figure(figsize=(8, 5))
    sns.barplot(x=age_avg.index, y=age_avg.values, palette="magma")
    plt.title("Average Weight Gain by Age Group", fontsize=14, fontweight="bold")
    plt.ylabel("Average Weight Gain (kg)", fontsize=12)
    plt.xlabel("Age Group", fontsize=12)
    plt.savefig("chart3_age_groups.png", dpi=300, bbox_inches="tight")
    plt.close()

    print("✅ Charts generated successfully.")

if __name__ == "__main__":
    create_charts()