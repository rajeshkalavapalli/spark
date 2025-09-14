from pyspark.sql import SparkSession
from pyspark.sql import functions as F
from pyspark.sql import types as T

spark = SparkSession.builder.appName("L1").getOrCreate()

data = [("Laptop", 75000, 10),
        ("Mouse", 1200, 150),
        ("Keyboard", 2500, 80),
        ("Monitor", 15000, 20),
        ("Phone", 45000, 30)]
cols = ["product", "price", "stock"]

df = spark.createDataFrame(data, cols)
df.show()           # show rows (action)
df.printSchema()    # show schema / types
