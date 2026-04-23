# 📊 HR Analytics — Employee Attrition Intelligence Dashboard

A professional, dark-themed HR analytics dashboard built with **Streamlit** and **Matplotlib**, 
designed for **senior HR leaders and C-suite executives** to explore workforce attrition trends, 
identify risk segments, and drive data-informed retention strategies.

---

## 🚀 Quick Start

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Place your data file
Ensure `HR-Employee-Attrition.xlsx` is in the same folder as `app.py`.

### 3. Run the dashboard
```bash
streamlit run app.py
```

The app opens automatically at **http://localhost:8501**

---

## 📋 Dashboard Sections

| Section | Description |
|---------|-------------|
| 🏠 **Overview & KPIs** | Executive KPI strip, attrition split, department breakdown, overtime impact |
| 👥 **Demographics Analysis** | Age, gender, marital status, business travel attrition profiles |
| 💼 **Job & Role Insights** | Job role heatmap, job level, stock options, education field |
| 😊 **Satisfaction & Wellbeing** | Job satisfaction, work-life balance, environment, commute distance, promotion gaps |
| 💰 **Compensation Analysis** | Income gaps, salary hike effectiveness, experience-based patterns |
| 🧭 **Dashboard — All Charts** | Full executive dashboard with all 15+ charts + executive summary |

---

## 🎨 Design Features

- **Dark theme** with gradient backgrounds and glassmorphism-style cards
- **Animated CSS** transitions and hover effects
- **KPI cards** with colour-coded indicators (red/green/blue/purple)
- **Insight boxes** below every chart with business context
- **Sidebar filters** for Department and Gender
- **Framed analytical questions** before every visualization

---

## 📊 Charts Included

1. Overall Attrition Donut Chart
2. Attrition Rate by Department (Horizontal Bar)
3. Overtime Impact (Stacked + Rate Bar)
4. Age Group Distribution + Rate
5. Gender Attrition Comparison
6. Marital Status Attrition Rate
7. Business Travel Frequency Impact
8. Job Role Risk Horizontal Bar
9. Job Level Attrition Rate
10. Stock Option Level vs Attrition
11. Education Field Attrition Rate
12. Job Satisfaction Gradient Bar
13. Work-Life Balance Impact
14. Environment Satisfaction
15. Distance from Home
16. Years Since Promotion
17. Monthly Income Distribution (KDE)
18. Income Gap: Leavers vs Stayers
19. Salary Hike % Analysis
20. Total Working Years
21. Job Role Risk Heatmap (Color gradient)

---

## 📁 Project Structure

```
hr_dashboard/
├── app.py                       ← Main Streamlit application
├── requirements.txt             ← Python dependencies
├── HR-Employee-Attrition.xlsx   ← Dataset (IBM HR Analytics)
└── README.md                    ← This file
```

---

## 🔧 Dataset

**IBM HR Analytics Employee Attrition & Performance**  
- **1,470 employees** · **35 features**  
- Source: IBM / Kaggle  
- Key variables: Age, Department, JobRole, Attrition, MonthlyIncome, JobSatisfaction, OverTime, and more

---

## 💡 Key Insights from the Data

- **16.1% overall attrition rate** — above industry average of 10–12%
- **Sales Representatives** have the highest churn at **39.8%**
- **Overtime workers** leave at **3× the rate** of non-overtime employees
- **$2,046 monthly income gap** between leavers and stayers
- **Single employees** churn at **25.5%** vs 12.5% for married
- **Stock option Level 2** holders have the lowest attrition at **7.6%**

---

*Built with ❤️ using Streamlit, Matplotlib, Seaborn, and Pandas*
