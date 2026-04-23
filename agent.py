import csv
from datetime import datetime
import sys
import io

# Fix encoding for Windows
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

# Read CSV data
def load_data(filename):
    students = []
    with open(filename, 'r') as f:
        reader = csv.DictReader(f)
        for row in reader:
            students.append({
                'Student_ID': row['Student_ID'],
                'Name': row['Name'],
                'Department': row['Department'],
                'Year': int(row['Year']),
                'Total_Fee': int(row['Total_Fee']),
                'Paid_Amount': int(row['Paid_Amount']),
                'Due_Date': row['Due_Date'],
                'Days_Late': int(row['Days_Late']),
                'Previous_Delay_Count': int(row['Previous_Delay_Count']),
                'Penalty': int(row['Penalty'])
            })
    return students

# Calculate Pending Amount
def calculate_pending(student):
    return student['Total_Fee'] - student['Paid_Amount']

# Calculate Risk Score
def calculate_risk_score(student):
    pending_amount = calculate_pending(student)
    days_late = student['Days_Late']
    previous_delay = student['Previous_Delay_Count']
    paid_amount = student['Paid_Amount']
    total_fee = student['Total_Fee']
    
    payment_ratio = paid_amount / total_fee if total_fee > 0 else 0
    
    risk_score = (previous_delay * 2) + (10 / (days_late + 1)) - payment_ratio
    return round(risk_score, 2)

# Classify students by risk
def classify_risk(risk_score):
    if risk_score >= 5:
        return 'High Risk'
    elif risk_score >= 2:
        return 'Medium Risk'
    else:
        return 'Low Risk'

# Main AI Agent
def analyze_students(students):
    print("=" * 100)
    print("SMART AI-BASED FEE MANAGEMENT SYSTEM - STUDENT ANALYSIS REPORT")
    print("=" * 100)
    print()
    
    # Calculate statistics
    high_risk_students = []
    medium_risk_students = []
    low_risk_students = []
    
    total_fees = 0
    total_paid = 0
    total_penalty = 0
    total_pending = 0
    
    # Analyze each student
    student_analysis = []
    for student in students:
        pending = calculate_pending(student)
        risk_score = calculate_risk_score(student)
        risk_category = classify_risk(risk_score)
        
        student_analysis.append({
            'student': student,
            'pending': pending,
            'risk_score': risk_score,
            'risk_category': risk_category
        })
        
        total_fees += student['Total_Fee']
        total_paid += student['Paid_Amount']
        total_penalty += student['Penalty']
        total_pending += pending
        
        if risk_category == 'High Risk':
            high_risk_students.append({
                'student': student,
                'pending': pending,
                'risk_score': risk_score
            })
        elif risk_category == 'Medium Risk':
            medium_risk_students.append({
                'student': student,
                'pending': pending,
                'risk_score': risk_score
            })
        else:
            low_risk_students.append({
                'student': student,
                'pending': pending,
                'risk_score': risk_score
            })
    
    # Print summary statistics
    print("SUMMARY STATISTICS")
    print("-" * 100)
    print(f"Total Students: {len(students)}")
    print(f"Total Fees: ₹{total_fees:,}")
    print(f"Total Paid: ₹{total_paid:,}")
    print(f"Total Pending: ₹{total_pending:,}")
    print(f"Total Penalty: ₹{total_penalty:,}")
    print()
    print(f"Risk Classification:")
    print(f"  - High Risk Students: {len(high_risk_students)}")
    print(f"  - Medium Risk Students: {len(medium_risk_students)}")
    print(f"  - Low Risk Students: {len(low_risk_students)}")
    print()
    print("=" * 100)
    print()
    
    # Print full student analysis
    print("DETAILED STUDENT ANALYSIS")
    print("-" * 100)
    print(f"{'Student_ID':<10} {'Name':<15} {'Department':<10} {'Year':<5} {'Pending Amount':<18} {'Penalty':<10} {'Risk Score':<12} {'Category':<15}")
    print("-" * 100)
    
    for analysis in student_analysis:
        student = analysis['student']
        print(f"{student['Student_ID']:<10} {student['Name']:<15} {student['Department']:<10} {student['Year']:<5} ₹{analysis['pending']:<17,} ₹{student['Penalty']:<9} {analysis['risk_score']:<12} {analysis['risk_category']:<15}")
    
    print()
    print("=" * 100)
    print()
    
    # Print HIGH-RISK STUDENTS SEPARATELY
    print("🚨 HIGH-RISK STUDENTS - IMMEDIATE ACTION REQUIRED")
    print("-" * 100)
    print(f"{'Student_ID':<10} {'Name':<15} {'Department':<10} {'Year':<5} {'Total Fee':<15} {'Paid':<15} {'Pending':<15} {'Risk Score':<12} {'Delay History':<15}")
    print("-" * 100)
    
    if high_risk_students:
        for high_risk in sorted(high_risk_students, key=lambda x: x['risk_score'], reverse=True):
            student = high_risk['student']
            print(f"{student['Student_ID']:<10} {student['Name']:<15} {student['Department']:<10} {student['Year']:<5} ₹{student['Total_Fee']:<14,} ₹{student['Paid_Amount']:<14,} ₹{high_risk['pending']:<14,} {high_risk['risk_score']:<12} {student['Previous_Delay_Count']:<15}")
    else:
        print("No high-risk students found!")
    
    print()
    print("=" * 100)
    print()
    
    # Print medium-risk summary
    print(f"MEDIUM-RISK STUDENTS ({len(medium_risk_students)} students)")
    print("-" * 100)
    print(f"{'Student_ID':<10} {'Name':<15} {'Department':<10} {'Year':<5} {'Pending':<15} {'Risk Score':<12}")
    print("-" * 100)
    
    for medium_risk in sorted(medium_risk_students, key=lambda x: x['risk_score'], reverse=True)[:10]:
        student = medium_risk['student']
        print(f"{student['Student_ID']:<10} {student['Name']:<15} {student['Department']:<10} {student['Year']:<5} ₹{medium_risk['pending']:<14,} {medium_risk['risk_score']:<12}")
    
    if len(medium_risk_students) > 10:
        print(f"... and {len(medium_risk_students) - 10} more medium-risk students")
    
    print()
    print("=" * 100)
    print()
    
    # Department-wise analysis
    print("DEPARTMENT-WISE ANALYSIS")
    print("-" * 100)
    
    dept_stats = {}
    for analysis in student_analysis:
        dept = analysis['student']['Department']
        if dept not in dept_stats:
            dept_stats[dept] = {
                'count': 0,
                'total_fee': 0,
                'total_paid': 0,
                'total_pending': 0,
                'high_risk': 0,
                'medium_risk': 0,
                'low_risk': 0
            }
        
        dept_stats[dept]['count'] += 1
        dept_stats[dept]['total_fee'] += analysis['student']['Total_Fee']
        dept_stats[dept]['total_paid'] += analysis['student']['Paid_Amount']
        dept_stats[dept]['total_pending'] += analysis['pending']
        
        if analysis['risk_category'] == 'High Risk':
            dept_stats[dept]['high_risk'] += 1
        elif analysis['risk_category'] == 'Medium Risk':
            dept_stats[dept]['medium_risk'] += 1
        else:
            dept_stats[dept]['low_risk'] += 1
    
    print(f"{'Department':<12} {'Students':<10} {'Total Fee':<15} {'Total Paid':<15} {'Pending':<15} {'High Risk':<12} {'Avg Risk Level':<15}")
    print("-" * 100)
    
    for dept in sorted(dept_stats.keys()):
        stats = dept_stats[dept]
        avg_risk_level = (stats['high_risk'] * 3 + stats['medium_risk'] * 2 + stats['low_risk']) / stats['count']
        print(f"{dept:<12} {stats['count']:<10} ₹{stats['total_fee']:<14,} ₹{stats['total_paid']:<14,} ₹{stats['total_pending']:<14,} {stats['high_risk']:<12} {avg_risk_level:.2f}")
    
    print()
    print("=" * 100)
    print()
    
    # Year-wise analysis
    print("YEAR-WISE ANALYSIS")
    print("-" * 100)
    
    year_stats = {}
    for analysis in student_analysis:
        year = analysis['student']['Year']
        if year not in year_stats:
            year_stats[year] = {
                'count': 0,
                'total_fee': 0,
                'total_paid': 0,
                'total_pending': 0,
                'high_risk': 0
            }
        
        year_stats[year]['count'] += 1
        year_stats[year]['total_fee'] += analysis['student']['Total_Fee']
        year_stats[year]['total_paid'] += analysis['student']['Paid_Amount']
        year_stats[year]['total_pending'] += analysis['pending']
        
        if analysis['risk_category'] == 'High Risk':
            year_stats[year]['high_risk'] += 1
    
    print(f"{'Year':<6} {'Students':<10} {'Total Fee':<15} {'Total Paid':<15} {'Pending':<15} {'High Risk':<12} {'Collection %':<15}")
    print("-" * 100)
    
    for year in sorted(year_stats.keys()):
        stats = year_stats[year]
        collection_pct = (stats['total_paid'] / stats['total_fee'] * 100) if stats['total_fee'] > 0 else 0
        print(f"{year:<6} {stats['count']:<10} ₹{stats['total_fee']:<14,} ₹{stats['total_paid']:<14,} ₹{stats['total_pending']:<14,} {stats['high_risk']:<12} {collection_pct:.1f}%")
    
    print()
    print("=" * 100)
    print()
    
    # Penalty summary
    print("PENALTY ANALYSIS")
    print("-" * 100)
    
    penalty_students = [s for s in student_analysis if s['student']['Penalty'] > 0]
    total_penalty_amount = sum(s['student']['Penalty'] for s in penalty_students)
    
    print(f"Total Students with Penalties: {len(penalty_students)}")
    print(f"Total Penalty Amount: ₹{total_penalty_amount:,}")
    print(f"Average Penalty per Late Student: ₹{total_penalty_amount / len(penalty_students) if penalty_students else 0:,.0f}")
    print()
    
    print("Top 10 Students by Penalty Amount:")
    print("-" * 100)
    print(f"{'Student_ID':<10} {'Name':<15} {'Department':<10} {'Year':<5} {'Days Late':<12} {'Penalty Amount':<15}")
    print("-" * 100)
    
    for analysis in sorted(student_analysis, key=lambda x: x['student']['Penalty'], reverse=True)[:10]:
        student = analysis['student']
        if student['Penalty'] > 0:
            print(f"{student['Student_ID']:<10} {student['Name']:<15} {student['Department']:<10} {student['Year']:<5} {student['Days_Late']:<12} ₹{student['Penalty']:<14,}")
    
    print()
    print("=" * 100)

# Main execution
if __name__ == '__main__':
    try:
        students = load_data('data/fee_dataset_200.csv')
        analyze_students(students)
        print("\n✓ Analysis completed successfully!")
    except FileNotFoundError:
        print("Error: fee_dataset_200.csv not found in data folder!")
    except Exception as e:
        print(f"Error: {str(e)}")
