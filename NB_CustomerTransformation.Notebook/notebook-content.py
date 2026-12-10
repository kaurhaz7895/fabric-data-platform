# Fabric notebook source

# METADATA ********************

# META {
# META   "kernel_info": {
# META     "name": "synapse_pyspark"
# META   },
# META   "dependencies": {}
# META }

# CELL ********************

# Contoso Customer Transformation
# Developer: Developer A

customers = [
    (101, "Amit", "Retail"),
    (102, "Neha", "Corporate"),
    (103, "Rahul", "Retail")
]

columns = ["CustomerID", "CustomerName", "CustomerSegment"]

df = spark.createDataFrame(customers, columns)

display(df)

# METADATA ********************

# META {
# META   "language": "python",
# META   "language_group": "synapse_pyspark"
# META }
