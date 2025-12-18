import pandas as pd
from datetime import datetime
DB_Name = "sales_data.csv"

def load_main_data():
    with open(DB_Name , "r") as file:
        return pd.read_csv(DB_Name)
        


df = load_main_data()
df['Date'] = pd.to_datetime(df['Date'])
df['YearMonth'] = df['Date'].dt.to_period("M")

total_by_product = df.groupby('Product' , as_index=False)['Total'].sum()
total_by_month = df.groupby('YearMonth', as_index=False)['Total'].sum()
top_five_best_sale = df.groupby('Product')['Quantity'].sum().sort_values(ascending=False).head(5)

total_by_month.to_csv("sales_by_month.csv" , index=False)
top_five_best_sale.to_csv("top_5.csv" , index=False)

average_sale = round(df['Total'].mean(),2)


print("=== SALES DATA ANALYSIS ===")

print(f"  Loaded {len(df)} sales record")
print("--- Total Sales By Product ---")
print(total_by_product)
total_by_product.to_csv("sales_by_product.csv" , index=False)
print("Saved to sales_by_product.csv")
# ============================================
print("--- Total Sales By Month ---")
print(total_by_month)
total_by_month.to_csv("sales_by_month.csv" , index=False)
print("Saved to sales_by_month.csv")
# ============================================
print("--- Top 5 Best-Selling Products ---")
print(top_five_best_sale)
top_five_best_sale.to_csv("top_5.csv" , index=False)
print("Saved to top_5.csv.csv")
# ============================================
print("--- Average Sale Amount ---")
print(f"Average: {average_sale}")

print("Analysis Completed!")



# print(total_by_category)
# print(total_by_month)
# print(df)
# print(top_five_best_sale)
# print(round(average_sale,2))
