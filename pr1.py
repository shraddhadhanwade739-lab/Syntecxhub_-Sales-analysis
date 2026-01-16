import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from reportlab.platypus import SimpleDocTemplate, Paragraph, Image
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import inch

# -------------------------------
# STEP 1: Create Retail Dataset
# -------------------------------
np.random.seed(42)

data = {
    "Order_ID": range(1001, 1301),
    "Order_Date": pd.date_range(start="2023-01-01", periods=300, freq="D"),
    "Product": np.random.choice(
        ["Laptop", "Mobile", "Headphones", "Smartwatch", "Tablet"], 300
    ),
    "Region": np.random.choice(
        ["North", "South", "East", "West"], 300
    ),
    "Quantity": np.random.randint(1, 5, 300),
    "Unit_Price": np.random.randint(500, 50000, 300)
}

df = pd.DataFrame(data)
df["Revenue"] = df["Quantity"] * df["Unit_Price"]
df["Month"] = df["Order_Date"].dt.month_name()

# -------------------------------
# STEP 2: KPI Calculations
# -------------------------------
total_revenue = df["Revenue"].sum()
average_order_value = df["Revenue"].mean()

top_products = df.groupby("Product")["Revenue"].sum().sort_values(ascending=False)
top_regions = df.groupby("Region")["Revenue"].sum().sort_values(ascending=False)
monthly_sales = df.groupby("Month")["Revenue"].sum()

# -------------------------------
# STEP 3: Visualizations
# -------------------------------

# Monthly Sales Trend
plt.figure()
monthly_sales.plot(kind="line", marker="o")
plt.title("Monthly Revenue Trend")
plt.xlabel("Month")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("monthly_trend.png")
plt.close()

# Top Products
plt.figure()
top_products.plot(kind="bar")
plt.title("Top Products by Revenue")
plt.ylabel("Revenue")
plt.tight_layout()
plt.savefig("top_products.png")
plt.close()

# Revenue by Region
plt.figure()
top_regions.plot(kind="bar")
plt.title("Revenue by Region")
plt.ylabel("Revenue")
plt.tight_layout()
plt.savefig("region_sales.png")
plt.close()

# -------------------------------
# STEP 4: One-Page PDF Summary
# -------------------------------
pdf = SimpleDocTemplate(
    "Retail_Sales_Analysis_Report.pdf",
    pagesize=A4
)

styles = getSampleStyleSheet()
elements = []

elements.append(Paragraph("<b>Retail Sales Performance Summary</b>", styles["Title"]))
elements.append(Paragraph(
    f"""
    <b>Total Revenue:</b> ₹{total_revenue:,.2f}<br/>
    <b>Average Order Value:</b> ₹{average_order_value:,.2f}<br/>
    <b>Top Product:</b> {top_products.idxmax()}<br/>
    <b>Top Region:</b> {top_regions.idxmax()}
    """,
    styles["Normal"]
))

elements.append(Image("monthly_trend.png", width=4*inch, height=2*inch))
elements.append(Image("top_products.png", width=4*inch, height=2*inch))
elements.append(Image("region_sales.png", width=4*inch, height=2*inch))

elements.append(Paragraph(
    """
    <b>Business Recommendations:</b><br/>
    • Increase inventory for high-revenue products.<br/>
    • Focus marketing campaigns in top-performing regions.<br/>
    • Launch seasonal promotions during peak months.
    """,
    styles["Normal"]
))

pdf.build(elements)

print("✅ Retail Sales Analysis Completed")
print("📄 PDF Report Generated: Retail_Sales_Analysis_Report.pdf")
