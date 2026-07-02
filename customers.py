import pandas as pd



def load_data():
    customers = pd.read_csv("data/customers.csv")
    return customers



def title():
    print("""
--------------------------
CUSTOMER INSIGHTS ANALYZER
--------------------------""")



def customer_analysis(customers):
    # Q1: How many customers are there in total?
    total_customers = customers.shape[0]
    print(f"""
Total Number of Customers: 
{total_customers}""")

    #Q2: How many unique countries are represented in the customer data?
    unique_countries = customers["Country"].nunique()
    print(f"""
Number of Unique Countries: 
{unique_countries}""")

    #Q3: How many new customers are there?
    new_customers = customers["Customer_Type"].value_counts()
    print(f"""
Number of New Customers: 
{new_customers["New"]}""")

    #Q4: How many new customers are there?
    print(f"""
Number of Returning Customers: 
{new_customers["Returning"]}""") # Using the same variable as before

    #Q5: What is the average customer age?
    average_age_customer = customers["Age"].mean()
    print(f"""
Average Customer Age: 
{average_age_customer:.0f}""")
    


def filtering_data(customers):
    #Q1: Show all customers from Switzerland
    swiss_customers = customers[customers["Country"] == "Switzerland"]
    print(f"""
Customers from Switzerland: 
{swiss_customers}""")
    
    #Q2: Show all customers under 30 years old
    under_30_customers = customers[customers["Age"] <= 30]
    print(f"""
Customers under 30 yrs old:
{under_30_customers}""")
    
    #Q3: Show all customers who have spent more than 3000
    expensive_customers = customers[customers["Total_Spent"] >= 3000]
    print(f"""
Customers who have spent more than 3000:
{expensive_customers}""")
    
    #Q4: Show returning customers who have spent more than 2500 and are returning
    returning_expensive_customers = customers[(customers["Total_Spent"] >= 2500) & (customers["Customer_Type"] == "Returning")]
    print(f"""
Customer who are returning and spent more than 2500:
{returning_expensive_customers}""")
    
    #Q5: Show customers from Germany or France
    german_french_customers = customers[(customers["Country"] == "France" ) | (customers["Country"] == "Germany")]
    print(f"""
Customers from Germany or France:
{german_french_customers}""")



def sorting_data(customers):
    #Q1: Top 5 spending customers
    top_spending_customers = customers.sort_values(by="Total_Spent", ascending = False).head(5)[["Customer_ID","Name","Age", "Gender","Country","Total_Spent"]].reset_index(drop=True)
    print(f"""
Top 5 Spending Customers:
{top_spending_customers}""")
    
    #Q2: Top 5 customers by amount of orders
    top_spending_customers = customers.sort_values(by="Orders", ascending = False).head(5)[["Customer_ID","Name","Age", "Gender","Country","Orders"]].reset_index(drop=True)
    print(f"""
Top 5 Spending Customers:
{top_spending_customers}""")
    
    #Q3: Youngest customer
    youngest_customer = customers["Age"].min()
    print(f"""
Youngest Customer:
{youngest_customer}""")
    
    #Q4: Oldest customer
    oldest_customer = customers["Age"].max()
    print(f"""
Oldest Customer:
{oldest_customer}""")
    


def business_analysis(customers):
    #Q1: Which country generated the most revenue?
    most_revenue_country = customers.groupby("Country")["Total_Spent"].sum().idxmax()
    print(f"""
Country with Most Revenue:
{most_revenue_country}""")
    
    #Q2: Which customer type spent the most money?
    most_money_customer = customers.groupby("Customer_Type")["Total_Spent"].sum().idxmax()
    print(f"""
Customer Type that spent the most Money:
{most_money_customer}""")
    
    #Q3: Which favorite category is the most popular?
    most_popular_category = customers["Favorite_Category"].value_counts().idxmax()
    print(f"""
Most Popular Customer Category:
{most_popular_category}""")
    
    #Q4: Which category generates the most revenue?
    most_revenue_category = customers.groupby("Favorite_Category")["Total_Spent"].sum().idxmax()
    print(f"""
Favorite Category generating the Most Revenue:
{most_revenue_category}""")
    
    #Q5: Which country has the highest average spending?
    highest_spending_country = customers.groupby("Country")["Total_Spent"].mean().idxmax()
    print(f"""
Country with Highest Average spending;
{highest_spending_country}""")

    #Q6: Which customer has spent the most money?
    highest_spending_customer = customers.loc[customers["Total_Spent"].idxmax(), "Name"]
    print(f"""
Highest spending Customer:
{highest_spending_customer}""")


def main():
    customers = load_data()
    load_data()
    title()
    customer_analysis(customers)
    filtering_data(customers)
    sorting_data(customers)
    business_analysis(customers)
    print("")



if __name__ == "__main__":
    main()
