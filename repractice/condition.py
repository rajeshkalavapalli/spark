# Create a new column "category" where salary between 50k–65k is "Medium", above 65k "High", otherwise "Low"?

from pyspark.sql import SparkSession 
spark = SparkSession.builder.addName('condition').getOrCreate()

from pyspark.sql.functions import col ,when 
df_emp = spark.read.csv('',header=True, inferSchema = False)

df_category =df_emp.withColumn('category',
                                when(col('salary')bitween(50000,65000) 'Medium'),
                                (salary)>65000 'high', 
                                .otherwise('low')
)

df_category.show()