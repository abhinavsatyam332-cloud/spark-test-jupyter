# Name: Abhinav Gadekar
# PRN: 260840128003

from pyspark.sql import SparkSession
import pyspark.sql.functions as F

spark = SparkSession. \
    builder. \
    enableHiveSupport(). \
    appName('Demo'). \
    master('local[*]'). \
    getOrCreate()

file_path = 'file:///home/talentum/test-jupyter/P3/M2/SM2/2_ConditionalDataFramecolumnoperations/Dataset/DallasCouncilVoters.csv.gz'

voter_df = spark.read.format('csv') \
    .options(header=True) \
    .load(file_path) \
    .withColumn('splits', F.split(F.col('VOTER_NAME'), r'\s+')) \
    .withColumn('first_name', F.col('splits').getItem(0)) \
    .withColumn( \
        'last_name', \
        F.when( \
            F.size('splits') > 2, \
            F.concat( \
                F.col('splits').getItem(1), \
                F.lit(' '), \
                F.col('splits').getItem(F.size('splits') - 1), \
            ), \
        ).otherwise(F.col('splits').getItem(F.size('splits') - 1)), \
    ) \
    .drop('splits')

voter_df.show(truncate=False)
spark.stop()
