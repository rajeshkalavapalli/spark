Select name and salary columns only.
Filter employees with salary > 60000.
Filter employees in Finance department with salary < 65000.

from pyspark.sql import SparkSession 
spark = SparkSession.builder.appName('filter').getOrCreate()

from pyspark.Sql.functions import col 

df_emp = spark.read.csv('',header=True, inferSchema = True)
#Select name and salary columns only.
only_name = df_emp.select('name','salary').show

#Filter employees with salary > 60000.
df_emp.filter(col('salary')>60000).show

#Filter employees in Finance department with salary < 65000.
df_emp.filter(col('department')=="Finance" & col('salary')>65000) 

