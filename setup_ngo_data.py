'''
A Nairobi NGO running a nutrition program across three counties needs to present six-month outcomes to a donor in a 10-minute meeting. 
The donor is not a data person. Raw numbers will lose them. 
Stories with charts will keep them.

Create a dataset of nutrition program outcomes (county, participant age group, weight gain kg, sessions attended, months in program). 
Find three findings: 
one about which county performed best, 
one about whether attendance correlates with outcomes, 
one about age group differences. 
Write a headline for each finding in plain language with no jargon and no statistics in the headline. Choose the right chart type for each. 
Present all three findings aloud to yourself or a friend in under five minutes. 
Write down any question they ask that you cannot immediately answer from your data.

Push the charts and three headlines to GitHub. 
Add a pricing note: what would you charge an NGO for a six-month program analysis?
'''

import pandas as pd
import numpy as np

def generate_data():
    np.random.seed(42)
    n = 300 # 300 participants
    
    counties = ["Nairobi", "Kisumu", "Mombasa"]
    age_groups = ["Children (0-5)", "Children (6-12)", "Teens (13-18)"]
    
    data = []
    
    for i in range(n):
        county = np.random.choice(counties)
        age = np.random.choice(age_groups)
        
        # Simulate attendance (0 to 24 sessions over 6 months)
        sessions = np.random.randint(5, 25)
        
        # Simulate weight gain (kg): 
        # Base gain + bonus for more sessions + county variations + age variations
        base_gain = np.random.uniform(1.0, 3.0)
        attendance_bonus = (sessions * 0.1) # More sessions = more gain
        
        county_bonus = 0
        if county == "Kisumu":
            county_bonus = 1.5 # Kisumu performed best
            
        age_bonus = 0
        if age == "Children (0-5)":
            age_bonus = 0.8 # Younger kids gained more
            
        weight_gain = base_gain + attendance_bonus + county_bonus + age_bonus
        weight_gain = round(weight_gain, 1)
        
        data.append({
            "participant_id": f"P-{i+1:03d}",
            "county": county,
            "age_group": age,
            "weight_gain_kg": weight_gain,
            "sessions_attended": sessions,
            "months_in_program": 6
        })
        
    df = pd.DataFrame(data)
    df.to_csv("nutrition_outcomes.csv", index=False)
    print("✅ Generated nutrition_outcomes.csv")

if __name__ == "__main__":
    generate_data()