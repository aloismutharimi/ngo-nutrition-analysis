# Nairobi NGO — Nutrition Program Outcomes Analysis

An end-to-end data analysis project for a Nairobi-based NGO. This project analyzes six months of nutrition program outcomes across three counties to prepare a 10-minute donor presentation. 

The goal was to transform raw participant data into three clear, jargon-free visual stories that prove program impact.

## The Three Key Findings (For the Donor)

### 1. County Performance
**Headline:** *"Kisumu leads the program with the highest average weight gain among participants."*
![County Performance](chart1_county_performance.png)
*Why a bar chart: Allows the donor to instantly compare the performance of the three counties at a glance.*

### 2. Attendance and Outcomes
**Headline:** *"Consistent attendance directly translates to better health outcomes for participants."*
![Attendance vs Outcomes](chart2_attendance_outcomes.png)
*Why a scatter plot: The trend line visually proves that the more sessions a participant attends, the more weight they gain. This is a powerful argument for continued program funding.*

### 3. Age Group Differences
**Headline:** *"Our program is most effective for younger children, who show the strongest physical improvements."*
![Age Group Differences](chart3_age_groups.png)
*Why a bar chart: Clearly highlights the difference in impact across age groups, justifying targeted focus on early childhood nutrition.*

## 📊 How to Run
1. Install requirements: 

    ```bash
    pip install pandas matplotlib seaborn
    ```

2. Generate the sample data: 

    ```bash
    python setup_ngo_data.py
    ```

3. Generate the charts: 

    ```bash
    python analyze_ngo.py
    ```

## 💰 Consulting Pricing Note

**What would you charge an NGO for a six-month program analysis?**

**Market Rate (Consulting Firm):** KES 150,000 - 250,000
*International development firms charge this for M&E (Monitoring & Evaluation) reporting, including data cleaning, visualization, and donor-ready reporting.*

**My Freelance Rate:**
- **One-time Analysis & Donor Deck:** KES 60,000
- *Includes:* Data cleaning, statistical analysis, generation of 3 donor-ready charts, and writing the narrative headlines.

**Why this price?**
Donors don't fund spreadsheets; they fund *stories*. This analysis does not just report that weight gain happened—it proves *where* it happened best (Kisumu), *why* it happened (attendance), and *who* it helped most (young children). That is the narrative that secures the next round of funding.

## Project Structure
```text
ngo-nutrition-analysis/
├── setup_ngo_data.py # Generates the sample dataset
├── analyze_ngo.py # Creates the three charts
├── nutrition_outcomes.csv # The raw data
├── chart1_county_performance.png
├── chart2_attendance_outcomes.png
├── chart3_age_groups.png
└── README.md
```
