import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

# Set seed for reproducibility
np.random.seed(42)
random.seed(42)

# Parameters
n_rows = 200
departments = ['CSE', 'ECE', 'MECH', 'CIVIL']
years = [1, 2, 3, 4]
total_fees = [40000, 45000, 50000, 60000]

data = []

for i in range(1, n_rows + 1):
    student_id = f'STU{i:03d}'
    name = f'Student_{i}'
    department = np.random.choice(departments)
    year = np.random.choice(years)
    total_fee = np.random.choice(total_fees)
    
    # Create uneven payment distribution
    risk_factor = np.random.random()
    if risk_factor < 0.1:  # 10% very low payment
        paid_amount = np.random.randint(500, 5000)
    elif risk_factor < 0.25:  # 15% partial payment
        paid_amount = np.random.randint(int(total_fee * 0.3), int(total_fee * 0.7))
    elif risk_factor < 0.35:  # 10% medium payment
        paid_amount = np.random.randint(int(total_fee * 0.7), int(total_fee * 0.9))
    else:  # 65% full or near-full payment
        paid_amount = np.random.randint(int(total_fee * 0.95), total_fee + 1)
    
    # Days late - realistic distribution
    late_factor = np.random.random()
    if late_factor < 0.6:  # 60% on-time
        days_late = 0
    elif late_factor < 0.8:  # 20% slightly late
        days_late = np.random.randint(1, 6)
    elif late_factor < 0.95:  # 15% moderately late
        days_late = np.random.randint(6, 12)
    else:  # 5% very late
        days_late = np.random.randint(12, 16)
    
    # Previous delay count (correlated with days_late)
    if days_late == 0:
        previous_delay = np.random.choice([0, 0, 0, 1, 1], p=[0.7, 0.15, 0.1, 0.03, 0.02])
    else:
        previous_delay = np.random.choice([0, 1, 2, 3, 4], p=[0.2, 0.4, 0.25, 0.1, 0.05])
    
    penalty = days_late * 50
    
    # Generate due date
    due_date = (datetime.now() - timedelta(days=np.random.randint(5, 30))).strftime('%Y-%m-%d')
    
    data.append({
        'Student_ID': student_id,
        'Name': name,
        'Department': department,
        'Year': year,
        'Total_Fee': total_fee,
        'Paid_Amount': paid_amount,
        'Due_Date': due_date,
        'Days_Late': days_late,
        'Previous_Delay_Count': previous_delay,
        'Penalty': penalty
    })

df = pd.DataFrame(data)
df.to_csv('fee_dataset_200.csv', index=False)
print('Dataset generated successfully: fee_dataset_200.csv')
print(f'Total rows: {len(df)}')
print(f'Total fees collected: {df["Paid_Amount"].sum()}')
print(f'Total pending: {(df["Total_Fee"] - df["Paid_Amount"]).sum()}')
print(f'Total penalty: {df["Penalty"].sum()}')
