# CODSOFT TASK 3 – Data Visualization

## Project Overview
This project creates clear, meaningful visualizations of the Superstore Sales Dataset using Python. The goal is to present sales, profit, customer and discount patterns in a way that is easy to understand.

## Objectives
- Create bar, line, pie, histogram and scatter charts.
- Customize charts with titles, labels, legends and color schemes.
- Present insights with each visualization.
- Build an interactive dashboard in Power BI (bonus).

## Dataset
- Name: Superstore Sales Dataset
- Records: 9,994
- Columns: 21
- Format: CSV (`Sample_Superstore.csv`)

## Tools and Technologies
- Python
- Jupyter Notebook
- Pandas
- Matplotlib
- Seaborn
- Power BI (bonus dashboard)

## Visualizations Created
| Chart | Description | Key Insight |
|---|---|---|
| Bar chart | Sales and profit by category | Technology leads; Furniture has very low profit |
| Line chart | Monthly sales trend, 2014-2017 | Upward trend with a year-end peak |
| Pie chart | Sales share by customer segment | Consumer is about 50.6% of sales |
| Histogram | Distribution of discount | Most orders have 0% or 20% discount |
| Scatter plot | Discount vs profit by category | Discounts of 50% or more mostly cause losses |

## Key Insights
- Technology is the top category in both sales and profit.
- Furniture earns high sales but a very low profit margin.
- Sales peak every November and December.
- Consumers are the largest customer segment.
- Heavy discounts reduce profit and often lead to losses.

## Power BI Dashboard (Bonus)
An interactive dashboard with KPI cards, slicers (Region, Category, Year) and charts for sales and profit. See `Superstore_Dashboard.pbix` and the screenshot in `dashboard/`.

## Folder Structure
```
codsoft_task_3/
├── CODSOFT_TASK3_Visualization.ipynb
├── Sample_Superstore.csv
├── README.md
├── charts/
│   ├── category_bar.png
│   ├── monthly_sales_line.png
│   ├── segment_pie.png
│   ├── discount_hist.png
│   └── discount_profit_scatter.png
└── dashboard/
    ├── Superstore_Dashboard.pbix
    └── dashboard_screenshot.png
```

## How to Run
1. Install the libraries: `pip install pandas matplotlib seaborn`
2. Open `CODSOFT_TASK3_Visualization.ipynb` in Jupyter Notebook.
3. Run all cells from top to bottom. Charts are saved in the `charts/` folder.

## Author
Jyoti Yadav
Data Analytics Intern – CODSOFT