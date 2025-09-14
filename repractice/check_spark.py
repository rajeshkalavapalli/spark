# import os
# os.environ["PYSPARK_PYTHON"] = r"C:\Users\Lenovo\AppData\Local\Programs\Python\Python310\python.exe"
# os.environ["PYSPARK_DRIVER_PYTHON"] = r"C:\Users\Lenovo\AppData\Local\Programs\Python\Python310\python.exe"

from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("practice").getOrCreate()

data = [("Rajesh", 40), ("Ram", 60), ("Rajesh", 50), ("Anu", 30)]
df = spark.createDataFrame(data, ["name", "marks"])
df.show()
