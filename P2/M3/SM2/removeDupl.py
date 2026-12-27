from pyspark.sql import SparkSession

spark = SparkSession. \
    builder. \
    enableHiveSupport(). \
    appName('Demo'). \
    master('local[*]'). \
    getOrCreate()

sc = spark.sparkContext

file_path = "file:///home/talentum/test-jupyter/P2/M3/SM2/Dataset/people.csv"
 
people_df = spark.read.csv(file_path, header=True, inferSchema=True)

people_df_sub = people_df.select('name', 'sex', 'date of birth')
people_df_sub_nodup = people_df_sub.dropDuplicates()
#print(people_df_sub.count())
#print(people_df_sub_nodup.count())
 
print(people_df_sub.exceptAll(people_df_sub_nodup))



# command to execute
#  talentum@talentum-virtual-machine:/opt/spark3/bin$ ./spark-submit /home/talentum/test-jupyter/P2/M3/SM2/removeDupl.py                     