# TABLEAU DASHBOARD GUIDE - Fee Management System

## Overview
This guide explains how to build a comprehensive Tableau dashboard for analyzing student fee data using the fee_dataset_200.csv file.

---

## Step 1: Prepare Your Data in Tableau

### 1.1 Connect to Data Source
1. Open Tableau Desktop
2. Click **Connect to Data**
3. Select **Text File** and locate `fee_dataset_200.csv`
4. Click **Open**
5. Tableau will automatically detect columns and data types

### 1.2 Create Calculated Fields
In Tableau, create these calculated fields for enhanced analysis:

**Pending Amount**
```
[Total_Fee] - [Paid_Amount]
```

**Payment Percentage**
```
[Paid_Amount] / [Total_Fee] * 100
```

**Risk Score**
```
([Previous_Delay_Count] * 2) + (10 / ([Days_Late] + 1)) - ([Paid_Amount] / [Total_Fee])
```

**Risk Category**
```
IF [Risk_Score] >= 5 THEN "High Risk"
ELSEIF [Risk_Score] >= 2 THEN "Medium Risk"
ELSE "Low Risk"
END
```

**Days Late Category**
```
IF [Days_Late] = 0 THEN "On Time"
ELSEIF [Days_Late] <= 5 THEN "Slightly Late"
ELSEIF [Days_Late] <= 11 THEN "Moderately Late"
ELSE "Very Late"
END
```

---

## Step 2: Create Key Performance Indicators (KPIs)

### 2.1 Total Fees Dashboard
1. Create a new sheet named "KPI - Fees"
2. Drag **Total_Fee** to **Text** shelf
3. Create these KPIs:
   - Total Fees: `SUM(Total_Fee)`
   - Total Paid: `SUM(Paid_Amount)`
   - Total Pending: `SUM(Pending Amount)`
   - Total Penalty: `SUM(Penalty)`

Format each as a large metric display.

---

## Step 3: Department-wise Analysis

### 3.1 Department-wise Fee Payment Bar Chart
1. Create a new sheet: "Department Analysis"
2. **Rows**: Department
3. **Columns**: SUM(Total_Fee), SUM(Paid_Amount), SUM(Pending Amount)
4. Make it a **Bar Chart**
5. Add **Color** encoding to distinguish paid/pending
6. Add **Data Labels** showing amounts

### 3.2 Collection Rate by Department
1. Create a new calculated field:
   ```
   SUM([Paid_Amount]) / SUM([Total_Fee]) * 100
   ```
2. **Rows**: Department
3. **Columns**: Collection Rate (calculated field)
4. Make it a horizontal bar chart
5. Color code from red (low) to green (high)

---

## Step 4: Year-wise Analysis

### 4.1 Year-wise Fee Trends
1. Create a new sheet: "Year Analysis"
2. **Rows**: Year
3. **Columns**: SUM(Total_Fee), SUM(Paid_Amount)
4. Make it a **Dual Axis Line Chart** with markers
5. Add trend lines to show patterns

### 4.2 Payment Collection by Year
1. **Rows**: Year
2. **Columns**: SUM(Paid_Amount)
3. **Color**: Risk_Category (to see distribution)
4. Create a **Stacked Bar Chart**

---

## Step 5: Paid vs Pending Analysis

### 5.1 Overall Pie Chart
1. Create a new sheet: "Payment Status"
2. Drag **Paid_Amount** and **Pending Amount** to the view
3. **Rows**: Paid_Amount, Pending Amount
4. Make it a **Pie Chart**
5. Color: Green for Paid, Red for Pending
6. Add **Percentage Labels**

### 5.2 Paid vs Pending by Department
1. Create a new sheet: "Dept Payment Status"
2. **Rows**: Department
3. **Columns**: Paid_Amount, Pending Amount
4. Make it a **Stacked Bar Chart**
5. Add comparison line showing 50% mark

---

## Step 6: Penalty Analysis

### 6.1 Penalty Distribution by Department
1. Create a new sheet: "Penalty Analysis"
2. **Rows**: Department
3. **Columns**: SUM(Penalty)
4. Make it a **Bar Chart**
5. Color gradient from blue to red based on penalty amount

### 6.2 Students by Days Late and Penalty
1. Create a new sheet: "Late Payment Analysis"
2. **Rows**: Days_Late_Category
3. **Columns**: COUNT(Student_ID)
4. **Size**: SUM(Penalty)
5. Make it a **Bubble Chart**
6. Add **Color** by Risk_Category

### 6.3 Top 10 Students by Penalty
1. **Rows**: Student_ID, Name
2. **Columns**: SUM(Penalty)
3. **Filters**: Top 10 by Penalty
4. Make it a **Horizontal Bar Chart**
5. Sort descending by penalty amount

---

## Step 7: AI Risk Assessment Dashboard

### 7.1 Risk Distribution
1. Create a new sheet: "Risk Distribution"
2. **Rows**: Risk_Category
3. **Columns**: COUNT(Student_ID)
4. Make it a **Bar Chart**
5. Color: Red (High), Orange (Medium), Green (Low)
6. Add count labels

### 7.2 Risk Score Distribution Histogram
1. Create a new sheet: "Risk Score Distribution"
2. **Columns**: Risk_Score (make a bin with size 0.5)
3. **Rows**: COUNT(Student_ID)
4. Make it a **Histogram**
5. Add reference lines at 2 and 5 for thresholds
6. Annotate the thresholds

### 7.3 High-Risk Students by Department
1. Create a new sheet: "High Risk by Dept"
2. **Rows**: Department
3. **Columns**: COUNT(Student_ID)
4. **Filters**: Risk_Category = "High Risk"
5. Color code by department
6. Show as a heat map or bar chart

### 7.4 Risk vs Payment Relationship
1. Create a new sheet: "Risk vs Payment"
2. **Columns**: Risk_Score
3. **Rows**: Payment_Percentage
4. **Details**: Student_ID, Name, Department
5. Make it a **Scatter Plot**
6. Size by Total_Fee
7. Color by Risk_Category
8. Add trend line showing correlation

---

## Step 8: Create Interactive Filters

Add these **Filters** to your dashboard:

1. **Department Filter** (multiselect)
   - Type: Multiple value (list)
   - Apply to all relevant sheets

2. **Year Filter** (multiselect)
   - Type: Multiple value (list)
   - Apply to all relevant sheets

3. **Risk Category Filter** (multiselect)
   - Values: High Risk, Medium Risk, Low Risk

4. **Payment Status Filter**
   - Values: Fully Paid, Partially Paid, Low Payment

---

## Step 9: Create Annotations and Insights

### Add Text Annotations for:

**Department Performance Insight**
- Annotation: "CSE has the highest fee collection at 85%"
- Add to appropriate visualization

**Risk Level Insight**
- Annotation: "25% of students are at high-risk status"
- Add to risk distribution chart

**Penalty Increase Alert**
- Annotation: "Year 4 students have 3x higher penalties"
- Add to year-wise penalty chart

**Payment Trend**
- Annotation: "Collection rate declining after Year 2"
- Add to year-wise analysis

---

## Step 10: Build the Master Dashboard

### 10.1 Create a Dashboard
1. Click **Dashboard** > **New Dashboard**
2. Set size to **1920 x 1080** (Full Screen)
3. Set layout to **Automatic**

### 10.2 Add Sheets to Dashboard
Arrange in this layout:

```
┌─────────────────────────────────────────────┐
│              KPI CARDS (4 columns)          │
│  Total Fee | Total Paid | Pending | Penalty │
└─────────────────────────────────────────────┘

┌──────────────────────┬──────────────────────┐
│   Department-wise    │    Year-wise Payment │
│   Fee Analysis       │    Trends (Line)     │
│   (Bar Chart)        │                      │
└──────────────────────┴──────────────────────┘

┌──────────────────────┬──────────────────────┐
│   Paid vs Pending    │   Penalty Analysis   │
│   (Pie Chart)        │   (Bar Chart)        │
└──────────────────────┴──────────────────────┘

┌─────────────────────────────────────────────┐
│      Risk Assessment - High Risk Students   │
│      (Table or Bar Chart)                   │
└─────────────────────────────────────────────┘

┌─────────────────────────────────────────────┐
│      Department | Year | Risk Category Filters
└─────────────────────────────────────────────┘
```

### 10.3 Add Filter Interactivity
1. Select **Department** filter
2. Click **Dashboard** > **Filter** > **Apply to All Sheets**
3. Repeat for **Year** and **Risk Category** filters

---

## Step 11: Create a Details Sheet with Full Student Data

### 11.1 Student Details Table
1. Create a new sheet: "Full Student List"
2. Add all columns:
   - Student_ID, Name, Department, Year
   - Total_Fee, Paid_Amount, Pending Amount
   - Days_Late, Previous_Delay_Count, Penalty
   - Risk_Score, Risk_Category

3. Make it a **Text Table**
4. Apply filters for Department, Year, Risk Category
5. Sort by Risk_Score (descending)

---

## Step 12: Create Story Presentation

Create a Tableau Story to guide stakeholders through insights:

**Slide 1: Executive Summary**
- Show KPI cards and key metrics
- Headline: "₹X Pending Fees Require Immediate Action"

**Slide 2: Department Performance**
- Show department-wise analysis
- Highlight best and worst performing departments

**Slide 3: Risk Assessment**
- Show risk distribution
- Highlight high-risk students

**Slide 4: Year-wise Trends**
- Show payment trends by year
- Identify declining payment patterns

**Slide 5: Action Items**
- List top 10 students requiring follow-up
- Show penalty breakdown
- Recommend collection strategies

---

## Step 13: Advanced Features (Optional)

### 13.1 Add Conditional Formatting
- High Risk = Red background
- Medium Risk = Yellow/Orange background
- Low Risk = Green background

### 13.2 Create Drill-down Views
- Click Department → Show year breakdown
- Click Year → Show individual student details
- Click Student → Show payment history

### 13.3 Add Tooltips
Show detailed information on hover:
- Student Name, ID, Department
- Total Fee, Paid Amount, Pending
- Payment Percentage, Days Late
- Risk Score and Category

---

## Step 14: Export and Share

### 14.1 Export Dashboard
1. Click **File** > **Export** > **PDF** or **Image**
2. Set size to **1920 x 1080**
3. Include all filters for recipients

### 14.2 Publish to Tableau Server
1. Click **File** > **Publish to Tableau Server**
2. Select workbook name
3. Set permissions for team access
4. Enable email subscriptions for automatic updates

---

## Best Practices for Tableau Dashboards

1. **Keep it Simple**: Max 6-8 visualizations per dashboard
2. **Use Colors Consistently**: Red = Negative, Green = Positive
3. **Add Annotations**: Explain key insights and metrics
4. **Use Filters Wisely**: Don't overcomplicate with too many filters
5. **Optimize for Mobile**: Test responsiveness on mobile devices
6. **Update Data Regularly**: Set refresh schedule for data source
7. **Add Context**: Include time period, data source, last update date
8. **Use Meaningful Titles**: Make it clear what each chart shows

---

## Key Performance Indicators to Track

1. **Collection Rate**: (Paid / Total) × 100
2. **Days to Collect**: Average days from due date to payment
3. **Default Rate**: % of students with pending payments
4. **Risk Index**: Weighted average of risk scores
5. **Penalty Recovery**: % of penalties collected
6. **Department Efficiency**: Revenue collection per department

---

## Troubleshooting Tips

**Issue**: Data not loading
- **Solution**: Verify CSV file format and column names

**Issue**: Calculated fields showing errors
- **Solution**: Check data type consistency (numeric vs. text)

**Issue**: Performance is slow
- **Solution**: Limit data rows shown, use extracts instead of live connections

**Issue**: Filters not working
- **Solution**: Ensure filters are applied to correct sheets

---

## Additional Resources

- Tableau Help: https://help.tableau.com
- Tableau Public Examples: https://public.tableau.com
- Tableau Community Forums: https://community.tableau.com

---

**Version**: 1.0
**Created**: April 2026
**Last Updated**: April 23, 2026
