Takes the name column,
If the name length is greater than 5, return "Long_Name",
Otherwise return "Short_Name".

from pyspark.sql import SparkSession
spark = SparkSession.builder.appName('udf').getOrCreate()

from pyspark.sql  import col, udf 
from pyspark.sql.types import IntegerType

df = saprk.read.csv('',header=True,inferSchema=True )

def name_lenth()
return user_name_length =df.select(length('name') >5 , "long_Name"
                                .otherwise('short_Name')
    )


name_udf = df.withColumn("user_name_lenth", user_name_length(df.user_name_length) )
 

name_udf.show()