from pyspark.sql import SparkSession
from pyspark.sql.functions import *

spark = SparkSession.builder \
    .appName("Ecommerce") \
    .master("local[*]") \
    .getOrCreate()

customers = spark.read.csv("customers.csv", header=True, inferSchema=True)
orders = spark.read.csv("orders.csv", header=True, inferSchema=True)
order_items = spark.read.csv("order_items.csv", header=True, inferSchema=True)
products = spark.read.csv("products.csv", header=True, inferSchema=True)
payments = spark.read.csv("payments.csv", header=True, inferSchema=True)
#
# customers.show()
# orders.show()
customers.write.mode("overwrite").parquet("customers_parquet")
# customers_parquet.show()
customers_parquet = spark.read.parquet("customers_parquet")
customers_parquet.show()
customers_parquet.printSchema()