import pandas as pd
from getpass import getpass
from sqlalchemy import create_engine
from sqlalchemy.engine import URL

password = getpass("Digite a senha do PostgreSQL: ")

connection_url = URL.create(
    "postgresql+psycopg2",
    username="postgres",
    password=password,
    host="localhost",
    port=5432,
    database="milano_store",
)

engine = create_engine(connection_url)

with engine.connect() as connection:
    df_customers = pd.read_sql("SELECT * FROM customers", connection)
    df_products = pd.read_sql("SELECT * FROM products", connection)
    df_orders = pd.read_sql("SELECT * FROM orders", connection)
    df_order_items = pd.read_sql("SELECT * FROM order_items", connection)

print("Conexão realizada com sucesso!")
print("Dados carregados para análise!")


df_sales = df_order_items.merge(
    df_products[["product_id", "product_name", "category"]],
    on="product_id"
)

df_sales = df_sales.merge(
    df_orders[["order_id", "customer_id", "status", "order_date"]],
    on="order_id"
)

df_sales = df_sales.merge(
    df_customers[["customer_id", "city"]],
    on="customer_id"
)

df_completed_sales = df_sales[
    df_sales["status"] == "completed"
].copy()

df_completed_sales["revenue"] = (
    df_completed_sales["quantity"] *
    df_completed_sales["unit_price"]
)

print("\nFaturamento por produto:")

print(
    df_completed_sales.groupby("product_name")["revenue"]
    .sum()
    .sort_values(ascending=False)
    .round(2)
)


print("\nFaturamento por categoria:")

print(
    df_completed_sales.groupby("category")["revenue"]
    .sum()
    .sort_values(ascending=False)
    .round(2)
)


df_city_sales = df_completed_sales.copy()

print("\nFaturamento por cidade:")

print(
    df_city_sales.groupby("city")["revenue"]
    .sum()
    .sort_values(ascending=False)
    .round(2)
)




df_customer_sales = df_city_sales.merge(
    df_customers[["customer_id", "name"]],
    on="customer_id"
)

print("\nFaturamento por cliente:")

print(
    df_customer_sales.groupby("name")["revenue"]
    .sum()
    .sort_values(ascending=False)
    .round(2)
)



df_customer_orders = df_customer_sales.groupby(
    ["customer_id", "name"]
).agg(
    total_revenue=("revenue", "sum"),
    total_orders=("order_id", "nunique")
)

df_customer_orders["average_order_value"] = (
    df_customer_orders["total_revenue"] /
    df_customer_orders["total_orders"]
)

print("\nTicket médio por cliente:")

print(
    df_customer_orders
    .sort_values("average_order_value", ascending=False)
    .round(2)
)


total_revenue = df_completed_sales["revenue"].sum()

total_orders = df_completed_sales["order_id"].nunique()

average_order_value = total_revenue / total_orders

print("\nResumo geral das vendas:")

print(f"Faturamento total: € {total_revenue:.2f}")
print(f"Total de pedidos concluídos: {total_orders}")
print(f"Ticket médio geral: € {average_order_value:.2f}")

df_completed_sales.to_csv(
    r"C:\Users\Jessica\OneDrive\Desktop\Milano_Store_Analytics\data\completed_sales.csv",
    index=False
)

print("\nArquivo completed_sales.csv criado!")
print("\nColunas do arquivo:")
print(df_completed_sales.columns.tolist())
