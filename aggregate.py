# ISM2411 Lab 15 - Aggregate & Chart - Capstone Warm-up
# Ananya Potdar
import calendar
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from matplotlib.ticker import StrMethodFormatter

# Load the cleaned sales data from Lab 14.
base = Path(__file__).resolve().parent
charts = base / 'charts'
charts.mkdir(exist_ok=True)
df = pd.read_csv(base / 'data' / 'clean_sales.csv')
df['order_date'] = pd.to_datetime(df['order_date'], errors='coerce')
sns.set_theme(style='whitegrid')

# Q1 - Which region generates the most total revenue?
region = df.groupby('region')['revenue'].sum().reset_index()
region = region.sort_values('revenue', ascending=False)
fig, ax = plt.subplots(figsize=(8, 5))
# Exercise 5: Seaborn replaces the matplotlib bar chart. Its barplot
# accepts column names directly and automatically provides a clean style.
sns.barplot(data=region, x='region', y='revenue', color='steelblue', ax=ax)
ax.set(title='Total Revenue by Region', xlabel='Region', ylabel='Total Revenue ($)')
ax.yaxis.set_major_formatter(StrMethodFormatter('${x:,.0f}'))
fig.tight_layout()
fig.savefig(charts / 'q1_revenue_by_region.png', dpi=150)
plt.close(fig)
leader = region.iloc[0]
region_above = (leader['revenue'] / region['revenue'].mean() - 1) * 100
q1 = f"The {leader['region']} region generated ${leader['revenue']:,.2f} in revenue, {region_above:.1f}% above the regional average."
print(q1)

# Q2 - Which month has the highest total revenue?
df['month'] = df['order_date'].dt.month
monthly = df.groupby('month')['revenue'].sum().reindex(range(1, 13), fill_value=0)
fig, ax = plt.subplots(figsize=(10, 5))
ax.plot(monthly.index, monthly.values, marker='o', color='teal')
ax.set(title='Monthly Revenue Trend', xlabel='Month', ylabel='Total Revenue ($)')
ax.set_xticks(range(1, 13))
ax.set_xticklabels(list(calendar.month_abbr)[1:])
ax.yaxis.set_major_formatter(StrMethodFormatter('${x:,.0f}'))
fig.tight_layout()
fig.savefig(charts / 'q2_monthly_trend.png', dpi=150)
plt.close(fig)
peak = monthly.idxmax()
above = (monthly.max() / monthly.mean() - 1) * 100
q2 = f"{calendar.month_name[peak]} had the highest revenue at ${monthly.max():,.2f}, which was {above:.1f}% above the monthly average."
print(q2)

# Q3 - How are individual order values distributed?
fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(df['revenue'].dropna(), bins=20, color='steelblue', edgecolor='white')
ax.set(title='Distribution of Order Revenue', xlabel='Order Revenue ($)', ylabel='Number of Orders')
ax.xaxis.set_major_formatter(StrMethodFormatter('${x:,.0f}'))
fig.tight_layout()
fig.savefig(charts / 'q3_order_distribution.png', dpi=150)
plt.close(fig)
mean = df['revenue'].mean()
median = df['revenue'].median()
skew = df['revenue'].skew()
print(f'Mean order size: ${mean:,.2f}')
print(f'Median order size: ${median:,.2f}')
if skew > 0.5:
    shape = 'right-skewed'
    meaning = 'the median better represents a typical order because large orders pull the mean upward'
elif skew < -0.5:
    shape = 'left-skewed'
    meaning = 'the median better represents a typical order because unusually low values pull the mean downward'
else:
    shape = 'approximately symmetric'
    meaning = 'the mean and median are both useful measures of a typical order'
q3 = f"Order revenue is {shape}, with a mean of ${mean:,.2f} and a median of ${median:,.2f}, so {meaning}."
print(q3)

# Q4 - Which product category contributes the most revenue?
# A horizontal bar chart makes it easy to compare categories and read long names.
category = df.groupby('product_category')['revenue'].sum().sort_values()
fig, ax = plt.subplots(figsize=(9, 5))
ax.barh(category.index, category.values, color='teal')
ax.set(title='Total Revenue by Product Category', xlabel='Total Revenue ($)', ylabel='Product Category')
ax.xaxis.set_major_formatter(StrMethodFormatter('${x:,.0f}'))
fig.tight_layout()
fig.savefig(charts / 'q4_custom.png', dpi=150)
plt.close(fig)
q4 = f"{category.idxmax()} generated the most revenue at ${category.max():,.2f}. This helps managers identify which product categories are major revenue contributors."
print(q4)

# Exercise 6 - Multiple aggregations
summary = df.groupby('region').agg(total_revenue=('revenue', 'sum'), order_count=('order_id', 'size'))
summary['average_order_value'] = summary['total_revenue'] / summary['order_count']
print('\nRegional summary:')
print(summary.round(2).to_string())
q6 = f"{summary['order_count'].idxmax()} has the most orders ({summary['order_count'].max():,}). {summary['average_order_value'].idxmax()} has the highest average order value (${summary['average_order_value'].max():,.2f})."
print(q6)

# Generate comment-ready findings for the lab submission.
# The setup command appends these to the script after it runs.
answers = [
    '', '# Findings and exercise answers', '# Q1: ' + q1,
    '# Q2: ' + q2, '# Q3: ' + q3, '# Q4: ' + q4,
    '# Exercise 6: ' + q6,
    '', '# Self-assessment',
    '# 1. The charts use clear titles, axis labels, dollar formatting, and appropriate',
    '# chart types to help a viewer understand the main findings quickly.',
    '# 2. ' + q1, '#    ' + q2, '#    ' + q3,
    '# 3. One useful practice point was selecting a chart type that fits each',
    '# business question and interpreting the results using numbers rather than',
    '# simply describing how the chart looks.',
]
(base / 'findings.txt').write_text('\n'.join(answers) + '\n', encoding='utf-8')

# Findings and exercise answers
# Q1: The South region generated $605,454.95 in revenue, 28.6% above the regional average.
# Q2: December had the highest revenue at $199,684.11, which was 26.5% above the monthly average.
# Q3: Order revenue is right-skewed, with a mean of $409.32 and a median of $144.99, so the median better represents a typical order because large orders pull the mean upward.
# Q4: Electronics generated the most revenue at $622,376.87. This helps managers identify which product categories are major revenue contributors.
# Exercise 6: South has the most orders (1,465). North has the highest average order value ($454.00).

# Self-assessment
# 1. The charts use clear titles, axis labels, dollar formatting, and appropriate
# chart types to help a viewer understand the main findings quickly.
# 2. The South region generated $605,454.95 in revenue, 28.6% above the regional average.
#    December had the highest revenue at $199,684.11, which was 26.5% above the monthly average.
#    Order revenue is right-skewed, with a mean of $409.32 and a median of $144.99, so the median better represents a typical order because large orders pull the mean upward.
# 3. One useful practice point was selecting a chart type that fits each
# business question and interpreting the results using numbers rather than
# simply describing how the chart looks.
