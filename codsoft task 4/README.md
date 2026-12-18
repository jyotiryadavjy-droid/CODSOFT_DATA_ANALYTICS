# CODSOFT Task 44: Customer Segmentation and Purchasing Behavior

## Objective
Analyze customer data to understand purchasing behavior, segment customers, identify the most valuable groups, and suggest marketing strategies.

## Dataset
Superstore Sales dataset: 9,994 order lines, 793 customers, 5,009 orders. The data has no age column, so segmentation uses **location**, **customer segment** and **buying patterns (RFM + K-Means)**.

## Tools
Python, Pandas, NumPy, Matplotlib, Seaborn, Scikit-learn, Jupyter Notebook.

## Approach
1. Overview of sales, profit and margin by customer segment.
2. Location segmentation by region and state, plus a Region x Category profit heatmap.
3. RFM analysis (Recency, Frequency, Monetary) with quintile scoring and named groups.
4. K-Means clustering (k = 4, chosen with the elbow method) on log-scaled RFM values.
5. Identification of top customers and a Pareto (cumulative sales) view.
6. Marketing strategy recommendations.

## Key Insights
- **Overall:** $2.30M sales, $286K profit, 12.5% margin.
- **Customer segment:** Consumers bring the most sales (about $1.16M, 409 customers), but Home Office has the best margin (14.0%) and Corporate follows at 13.0%.
- **Location:** West is the strongest region (14.9% margin, $108K profit). Central is the weakest at 7.9% margin despite $501K of sales.
- **RFM groups:** Champions are 13.4% of customers but 24.4% of revenue. At Risk customers (18.3% of customers) still account for 21.5% of revenue and $78K of profit, so they are worth winning back. Lost customers are the largest group at 21.6% of customers but only 12.5% of revenue.
- **K-Means:** Cluster 2 is the most valuable (258 customers, about 8.6 orders each, average spend $4,773, $163K profit). Cluster 3 is low value (83 customers, average spend $432, long inactive).
- **Concentration:** The top 20% of customers generate 48% of sales, so revenue is spread more evenly than a classic 80/20 pattern.
- **Top customer caution:** The highest spender, Sean Miller ($25K sales), has negative profit, so high sales do not always mean high value.

## Marketing Strategies
| Group | Strategy |
|---|---|
| Champions | Loyalty rewards, early access, referral program |
| Loyal Customers | Upsell premium products and bundles |
| Potential Loyalists | Follow-up offers to increase purchase frequency |
| New / Promising | Welcome series and second-purchase discount |
| At Risk | Win-back emails with personalised discounts |
| Lost | One last-chance coupon, then reduce spend |
| Central region | Reduce deep discounts and test local campaigns |

## Charts
Saved in the `charts/` folder: segment overview, location analysis, Region x Category heatmap, RFM groups, elbow plot, cluster scatter, and Pareto curve.

## Files
- `CODSOFT_TASK44_Customer_Segmentation.ipynb`
- `Sample_Superstore_utf8.csv`
- `charts/`
- `README.md`
