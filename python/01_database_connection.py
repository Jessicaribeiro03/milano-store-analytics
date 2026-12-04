import pandas as pd
from getpass import getpass
from sqlalchemy import create_engine, text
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

    df_customers = pd.read_sql(
        text("SELECT * FROM customers"),
        connection
    )

    df_products = pd.read_sql(
        text("SELECT * FROM products"),
        connection
    )

    df_orders = pd.read_sql(
        text("SELECT * FROM orders"),
        connection
    )

    df_order_items = pd.read_sql(
        text("SELECT * FROM order_items"),
        connection
    )


print("Conexão realizada com sucesso!")

print("\nClientes:")
print(df_customers)

print("\nQuantidade de clientes por cidade:")
print(df_customers["city"].value_counts())

print("\nProdutos:")
print(df_products)

print("\nQuantidade de produtos por categoria:")
print(df_products["category"].value_counts())

print("\nEstoque total por categoria:")
print(df_products.groupby("category")["stock"].sum())

print("\nPedidos:")
print(df_orders)


print("\nQuantidade de pedidos por status:")
print(df_orders["status"].value_counts())


print("\nItens dos pedidos:")
print(df_order_items)



df_sales = df_order_items.merge(
    df_products,
    on="product_id"
)

df_sales = df_sales.merge(
    df_orders[["order_id", "status"]],
    on="order_id"
)

df_completed_sales = df_sales[
    df_sales["status"] == "completed"
]

print("\nQuantidade vendida por produto (pedidos concluídos):")
print(
    df_completed_sales.groupby("product_name")["quantity"]
    .sum()
    .sort_values(ascending=False)
)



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


df_city_sales = df_completed_sales.merge(
    df_orders[["order_id", "customer_id"]],
    on="order_id"
)

df_city_sales = df_city_sales.merge(
    df_customers[["customer_id", "city"]],
    on="customer_id"
)

df_city_sales["revenue"] = (
    df_city_sales["quantity"] *
    df_city_sales["unit_price"]
)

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
    "name"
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
