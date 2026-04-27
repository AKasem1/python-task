# Project 3: Business Insights Report

**Team Members:**
* Tala Albaltan (202322003)
* Abeer Alzallal (202322110)
* Norah Alhamoudi (202412488)

## Question 1: How has our customer acquisition (subscription rate) trended over the years?
* **Motivation:** Understanding historical growth patterns is vital for forecasting future revenue and determining if past marketing campaigns were effective.
* **Method:** I converted the `Subscription Date` column to datetime objects using Pandas, extracted the `Subscription Year`, grouped the data by year, and plotted the counts on a line graph.
* **Result:** The line chart reveals the trajectory of new customer acquisitions over the lifespan of the company's dataset, highlighting specific peak years of user influx. *(See `fig/q1_yearly_trend.png`)*
* **Managerial Takeaway:** If the trend shows stagnation or decline in recent years, management must immediately investigate product-market fit or inject budget into fresh top-of-funnel marketing campaigns to revive growth.

## Question 2: Which countries represent our largest regional markets?
* **Motivation:** The business needs to know where its customers are located geographically to allocate localized marketing budgets and optimize server latencies for different regions.
* **Method:** I aggregated the dataset by the `Country` column using `value_counts()`, isolated the top 10 regions, plotted a bar chart, and exported these results to `outputs/top_regions.csv`. I also used a custom utility function to calculate the percentage of total users captured by the #1 country.
* **Result:** We identified the absolute top 10 countries driving our user base, showing exactly where our product is most popular. *(See `fig/q2_top_countries.png`)*
* **Managerial Takeaway:** Sales and marketing resources should be heavily prioritized toward these top regions. Furthermore, the UI/UX team should ensure the platform is perfectly translated and culturally localized for these specific top 10 countries.

## Question 3: Which companies have the most employees subscribed to our platform? (B2B Accounts)
* **Motivation:** Identifying which specific companies already have high user adoption allows the sales team to target them for Enterprise or B2B group licenses.
* **Method:** I grouped the data by the `Company` column to count occurrences of employee subscriptions, sorted them, and visualized the top 10 accounts using a horizontal bar chart to easily read the company names.
* **Result:** The data reveals the specific business entities that utilize our platform the most heavily on an individual employee level. *(See `fig/q3_top_companies.png`)*
* **Managerial Takeaway:** The Account Management team should proactively reach out to these specific top 10 companies to negotiate lucrative, bulk Enterprise Tier contracts, as product reliance is already proven.