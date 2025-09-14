from pyspark.sql import SparkSession
spark =SparkSession.builder.appName('test').getOrCreate()

import os
os.environ["PYSPARK_PYTHON"] = r"C:\Users\Lenovo\AppData\Local\Programs\Python\Python310\python.exe"
os.environ["PYSPARK_DRIVER_PYTHON"] = r"C:\Users\Lenovo\AppData\Local\Programs\Python\Python310\python.exe"

df =  spark.read.csv('D:\dataengineer_practice\repractice\students.csv', header=True ,inferSchema=True)
print(df.columns)
print(df.dtypes)