# Databricks notebook source
from pyspark.sql.functions import *
from pyspark.sql.types import *

# COMMAND ----------

data = [("John",25),("Alice",30),("Sunny",35)]
columns = ("name","age")
df=spark.createDataFrame(data,columns)
df.show()

# COMMAND ----------

df.renamed = df.withColumnRenamed("age","years")
df.renamed.display()

# COMMAND ----------

df_renamed2=df.withColumnRenamed("age","age_years").withColumnRenamed("name","full_name")
df_renamed2.display()

# COMMAND ----------

rename_dict={"name":"full_name","age":"age_years"}
for old_col,new_col in rename_dict.items():
    df=df.withColumnRenamed(old_col,new_col)
    df.display()
