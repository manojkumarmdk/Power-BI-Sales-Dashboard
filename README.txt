POWER BI SALES DASHBOARD - STEP BY STEP (15 MINUTES)

Think like a bank: Sales = Money coming in, Region = Branch, Product = Loan / Account type

FILES:
1. sales_data_raw.csv - messy data (duplicates, missing values)
2. clean_sales_data.py - Python cleaning script
3. sales_data_cleaned.csv - clean data for Power BI

STEP 1 - CLEAN IN PYTHON (2 min):
- Open clean_sales_data.py in VS Code
- Run: python clean_sales_data.py
- It will make sales_data_cleaned.csv

STEP 2 - OPEN IN POWER BI DESKTOP (Free):
- Download Power BI Desktop from Microsoft (free)
- Open -> Get Data -> Text/CSV -> Select sales_data_cleaned.csv -> Load

STEP 3 - MAKE 5 VISUALS (Drag & Drop):
1. KPI Card: Total Sales = SUM(Sales)
   DAX: Total Sales = SUM('sales_data_cleaned'[Sales])

2. Bar Chart - Sales by Region:
   X = Region, Y = Total Sales
   Result: South is highest

3. Bar Chart - Sales by Product:
   X = Product, Y = Total Sales
   Result: Laptop is highest

4. Line Chart - Monthly Trend:
   X = Month, Y = Total Sales
   Result: March is lowest (dip)

5. Table - Top Customers:
   Columns: Customer, Total Sales, Quantity
   Sort by Total Sales descending

DAX MEASURES TO PASTE IN POWER BI:
Total Sales = SUM('sales_data_cleaned'[Sales])
Total Orders = COUNTROWS('sales_data_cleaned')
Avg Order Value = DIVIDE([Total Sales], [Total Orders])

STEP 4 - ADD FILTERS (Slicers):
- Add Slicer for Region
- Add Slicer for Product
- Now when you click South, whole dashboard changes - like bank branch filter

STEP 5 - SAVE & SHARE:
- Save as Sales_Dashboard.pbix
- Publish to Power BI Service (free) -> Get link
- Take 2 screenshots for GitHub / Resume

WHAT TO SAY IN INTERVIEW:
"I cleaned messy sales data in Python - removed duplicates, filled missing customers, fixed dates. Then built WBR dashboard in Power BI with Total Sales, Region-wise, Product-wise, Monthly trend. Found South highest, Laptop highest, March dip due to low orders. Suggested to focus offers in South and check why March was low."
