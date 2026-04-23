import streamlit as st
import csv
import pandas as pd
from datetime import datetime
import plotly.graph_objects as go
import plotly.express as px

# Page configuration
st.set_page_config(page_title="Fee Management Dashboard", layout="wide", initial_sidebar_state="expanded")

# Custom CSS
st.markdown("""
<style>
    .metric-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 20px;
        border-radius: 10px;
        text-align: center;
    }
    .title {
        color: #333;
        text-align: center;
        margin-bottom: 30px;
    }
</style>
""", unsafe_allow_html=True)

# Load data
@st.cache_data
def load_data():
    df = pd.read_csv('data/fee_dataset_200.csv')
    df['Pending_Amount'] = df['Total_Fee'] - df['Paid_Amount']
    df['Payment_Percentage'] = (df['Paid_Amount'] / df['Total_Fee'] * 100).round(2)
    
    # Calculate Risk Score
    df['Risk_Score'] = (
        (df['Previous_Delay_Count'] * 2) + 
        (10 / (df['Days_Late'] + 1)) - 
        (df['Paid_Amount'] / df['Total_Fee'])
    ).round(2)
    
    # Classify Risk
    def classify_risk(score):
        if score >= 5:
            return 'High Risk'
        elif score >= 2:
            return 'Medium Risk'
        else:
            return 'Low Risk'
    
    df['Risk_Category'] = df['Risk_Score'].apply(classify_risk)
    return df

df = load_data()

# Header
st.markdown("<h1 class='title'>📊 Smart AI-Based Fee Management System</h1>", unsafe_allow_html=True)
st.markdown("<h3 style='text-align: center; color: #666;'>Analytics Dashboard with AI-Powered Risk Assessment</h3>", unsafe_allow_html=True)

# KPI Cards
col1, col2, col3, col4 = st.columns(4)

total_fees = df['Total_Fee'].sum()
total_paid = df['Paid_Amount'].sum()
total_pending = df['Pending_Amount'].sum()
total_penalty = df['Penalty'].sum()

with col1:
    st.metric("💰 Total Fees", f"₹{total_fees:,.0f}")

with col2:
    st.metric("✅ Total Paid", f"₹{total_paid:,.0f}")

with col3:
    st.metric("⏳ Total Pending", f"₹{total_pending:,.0f}")

with col4:
    st.metric("⚠️ Total Penalty", f"₹{total_penalty:,.0f}")

st.markdown("---")

# Main Dashboard Sections
tab1, tab2, tab3, tab4 = st.tabs(["📈 Analytics", "🎓 Student Details", "🤖 AI Risk Analysis", "📋 Reports"])

# TAB 1: Analytics
with tab1:
    st.subheader("Fee Collection Analytics")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Department-wise analysis
        st.subheader("Department-wise Fee Payment")
        dept_stats = df.groupby('Department').agg({
            'Total_Fee': 'sum',
            'Paid_Amount': 'sum',
            'Pending_Amount': 'sum'
        }).reset_index()
        dept_stats['Collection_Rate'] = (dept_stats['Paid_Amount'] / dept_stats['Total_Fee'] * 100).round(1)
        
        fig_dept = px.bar(dept_stats, x='Department', y=['Paid_Amount', 'Pending_Amount'],
                         title='Department-wise Payment Status',
                         labels={'value': 'Amount (₹)', 'variable': 'Status'},
                         color_discrete_map={'Paid_Amount': '#2ecc71', 'Pending_Amount': '#e74c3c'})
        fig_dept.update_layout(height=400)
        st.plotly_chart(fig_dept, use_container_width=True)
    
    with col2:
        # Year-wise analysis
        st.subheader("Year-wise Fee Payment Analysis")
        year_stats = df.groupby('Year').agg({
            'Total_Fee': 'sum',
            'Paid_Amount': 'sum',
            'Pending_Amount': 'sum'
        }).reset_index()
        year_stats['Collection_Rate'] = (year_stats['Paid_Amount'] / year_stats['Total_Fee'] * 100).round(1)
        
        fig_year = px.line(year_stats, x='Year', y=['Paid_Amount', 'Pending_Amount'],
                          title='Year-wise Payment Trends',
                          labels={'value': 'Amount (₹)', 'variable': 'Status'},
                          markers=True)
        fig_year.update_layout(height=400)
        st.plotly_chart(fig_year, use_container_width=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Paid vs Pending Pie Chart
        st.subheader("Overall Payment Status")
        pie_data = pd.DataFrame({
            'Status': ['Paid', 'Pending'],
            'Amount': [total_paid, total_pending]
        })
        fig_pie = px.pie(pie_data, labels='Status', values='Amount',
                        color_discrete_map={'Paid': '#2ecc71', 'Pending': '#e74c3c'},
                        title='Paid vs Pending Fees')
        fig_pie.update_layout(height=400)
        st.plotly_chart(fig_pie, use_container_width=True)
    
    with col2:
        # Penalty Analysis
        st.subheader("Penalty Distribution")
        penalty_data = df[df['Penalty'] > 0].copy()
        if len(penalty_data) > 0:
            penalty_by_dept = penalty_data.groupby('Department')['Penalty'].sum().reset_index()
            fig_penalty = px.bar(penalty_by_dept, x='Department', y='Penalty',
                               title='Department-wise Penalty Amount',
                               labels={'Penalty': 'Penalty (₹)'},
                               color='Penalty',
                               color_continuous_scale='Reds')
            fig_penalty.update_layout(height=400)
            st.plotly_chart(fig_penalty, use_container_width=True)
        else:
            st.info("No penalties in the current dataset")

# TAB 2: Student Details
with tab2:
    st.subheader("Full Student Fee Details")
    
    # Filters
    col1, col2, col3 = st.columns(3)
    
    with col1:
        dept_filter = st.multiselect('Department', df['Department'].unique(), 
                                     default=df['Department'].unique())
    
    with col2:
        year_filter = st.multiselect('Year', sorted(df['Year'].unique()), 
                                    default=sorted(df['Year'].unique()))
    
    with col3:
        risk_filter = st.multiselect('Risk Category', 
                                     ['High Risk', 'Medium Risk', 'Low Risk'],
                                     default=['High Risk', 'Medium Risk', 'Low Risk'])
    
    # Filter data
    filtered_df = df[
        (df['Department'].isin(dept_filter)) &
        (df['Year'].isin(year_filter)) &
        (df['Risk_Category'].isin(risk_filter))
    ].copy()
    
    # Display table
    display_cols = ['Student_ID', 'Name', 'Department', 'Year', 'Total_Fee', 'Paid_Amount', 
                   'Pending_Amount', 'Days_Late', 'Penalty', 'Risk_Score', 'Risk_Category']
    
    st.dataframe(
        filtered_df[display_cols].sort_values('Risk_Score', ascending=False),
        use_container_width=True,
        height=600
    )
    
    st.info(f"Showing {len(filtered_df)} out of {len(df)} students")

# TAB 3: AI Risk Analysis
with tab3:
    st.subheader("🤖 AI-Powered High-Risk Student Identification")
    
    col1, col2, col3, col4 = st.columns(4)
    
    high_risk = len(df[df['Risk_Category'] == 'High Risk'])
    medium_risk = len(df[df['Risk_Category'] == 'Medium Risk'])
    low_risk = len(df[df['Risk_Category'] == 'Low Risk'])
    
    with col1:
        st.metric("🔴 High Risk", high_risk)
    
    with col2:
        st.metric("🟡 Medium Risk", medium_risk)
    
    with col3:
        st.metric("🟢 Low Risk", low_risk)
    
    with col4:
        avg_risk_score = df['Risk_Score'].mean()
        st.metric("📊 Avg Risk Score", f"{avg_risk_score:.2f}")
    
    st.markdown("---")
    
    # High Risk Students
    st.subheader("🚨 HIGH-RISK STUDENTS - IMMEDIATE ACTION REQUIRED")
    
    high_risk_df = df[df['Risk_Category'] == 'High Risk'].sort_values('Risk_Score', ascending=False)
    
    if len(high_risk_df) > 0:
        col_display = ['Student_ID', 'Name', 'Department', 'Year', 'Total_Fee', 'Paid_Amount',
                      'Pending_Amount', 'Days_Late', 'Previous_Delay_Count', 'Penalty', 'Risk_Score']
        
        st.dataframe(high_risk_df[col_display], use_container_width=True, height=400)
        
        # Risk Score Distribution
        st.subheader("Risk Score Distribution")
        fig_risk_dist = px.histogram(df, x='Risk_Score', nbins=30,
                                    title='Risk Score Distribution',
                                    labels={'Risk_Score': 'Risk Score'},
                                    color_discrete_sequence=['#3498db'])
        fig_risk_dist.add_vline(x=5, line_dash="dash", line_color="red", 
                               annotation_text="High Risk Threshold", annotation_position="top right")
        fig_risk_dist.add_vline(x=2, line_dash="dash", line_color="orange",
                               annotation_text="Medium Risk Threshold", annotation_position="top left")
        st.plotly_chart(fig_risk_dist, use_container_width=True)
        
        # Risk by Department
        st.subheader("Risk Category Distribution by Department")
        risk_by_dept = pd.crosstab(df['Department'], df['Risk_Category'])
        fig_risk_dept = px.bar(risk_by_dept, barmode='group',
                              title='Risk Distribution by Department',
                              labels={'value': 'Number of Students', 'index': 'Department'})
        st.plotly_chart(fig_risk_dept, use_container_width=True)
    else:
        st.success("✅ No high-risk students found!")

# TAB 4: Reports
with tab4:
    st.subheader("📋 Summary Reports")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### Key Metrics")
        st.markdown(f"""
        - **Total Students**: {len(df)}
        - **Collection Rate**: {(total_paid/total_fees*100):.1f}%
        - **Total Fee**: ₹{total_fees:,.0f}
        - **Total Collected**: ₹{total_paid:,.0f}
        - **Total Pending**: ₹{total_pending:,.0f}
        - **Total Penalty**: ₹{total_penalty:,.0f}
        """)
    
    with col2:
        st.markdown("### Risk Summary")
        st.markdown(f"""
        - **High Risk**: {high_risk} students
        - **Medium Risk**: {medium_risk} students
        - **Low Risk**: {low_risk} students
        - **Avg Risk Score**: {avg_risk_score:.2f}
        - **Max Risk Score**: {df['Risk_Score'].max():.2f}
        - **Min Risk Score**: {df['Risk_Score'].min():.2f}
        """)
    
    st.markdown("---")
    
    st.markdown("### Department Summary")
    dept_summary = df.groupby('Department').agg({
        'Student_ID': 'count',
        'Total_Fee': 'sum',
        'Paid_Amount': 'sum',
        'Pending_Amount': 'sum',
        'Penalty': 'sum'
    }).rename(columns={'Student_ID': 'Students'})
    dept_summary['Collection %'] = (dept_summary['Paid_Amount'] / dept_summary['Total_Fee'] * 100).round(1)
    st.dataframe(dept_summary, use_container_width=True)
    
    st.markdown("### Year Summary")
    year_summary = df.groupby('Year').agg({
        'Student_ID': 'count',
        'Total_Fee': 'sum',
        'Paid_Amount': 'sum',
        'Pending_Amount': 'sum',
        'Penalty': 'sum'
    }).rename(columns={'Student_ID': 'Students'})
    year_summary['Collection %'] = (year_summary['Paid_Amount'] / year_summary['Total_Fee'] * 100).round(1)
    st.dataframe(year_summary, use_container_width=True)

# Footer
st.markdown("---")
st.markdown("<p style='text-align: center; color: #999;'>Smart Fee Management System v1.0 | © 2026</p>", unsafe_allow_html=True)
