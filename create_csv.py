import csv
import random
from datetime import datetime, timedelta

random.seed(42)

# Parameters
departments = ['CSE', 'ECE', 'MECH', 'CIVIL']
years = [1, 2, 3, 4]
total_fees = [40000, 45000, 50000, 60000]

# Prepare CSV headers and rows
rows = []
rows.append(['Student_ID', 'Name', 'Department', 'Year', 'Total_Fee', 'Paid_Amount', 'Due_Date', 'Days_Late', 'Previous_Delay_Count', 'Penalty'])

for i in range(1, 201):
    student_id = f'STU{i:03d}'
    name = f'Student_{i}'
    department = random.choice(departments)
    year = random.choice(years)
    total_fee = random.choice(total_fees)
    
    # Create uneven payment distribution
    risk_factor = random.random()
    if risk_factor < 0.1:  # 10% very low payment
        paid_amount = random.randint(500, 5000)
    elif risk_factor < 0.25:  # 15% partial payment
        paid_amount = random.randint(int(total_fee * 0.3), int(total_fee * 0.7))
    elif risk_factor < 0.35:  # 10% medium payment
        paid_amount = random.randint(int(total_fee * 0.7), int(total_fee * 0.9))
    else:  # 65% full or near-full payment
        paid_amount = random.randint(int(total_fee * 0.95), total_fee + 1)
    
    # Days late - realistic distribution
    late_factor = random.random()
    if late_factor < 0.6:  # 60% on-time
        days_late = 0
    elif late_factor < 0.8:  # 20% slightly late
        days_late = random.randint(1, 6)
    elif late_factor < 0.95:  # 15% moderately late
        days_late = random.randint(6, 12)
    else:  # 5% very late
        days_late = random.randint(12, 16)
    
    # Previous delay count (correlated with days_late)
    if days_late == 0:
        previous_delay = random.choices([0, 1], weights=[85, 15])[0]
    else:
        previous_delay = random.choices([0, 1, 2, 3, 4], weights=[20, 40, 25, 10, 5])[0]
    
    penalty = days_late * 50
    
    # Generate due date
    due_date = (datetime.now() - timedelta(days=random.randint(5, 30))).strftime('%Y-%m-%d')
    
    rows.append([student_id, name, department, year, total_fee, paid_amount, due_date, days_late, previous_delay, penalty])

# Write CSV file
with open('fee_dataset_200.csv', 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerows(rows)

print('Dataset generated: fee_dataset_200.csv')
print(f'Total rows: {len(rows) - 1}')
