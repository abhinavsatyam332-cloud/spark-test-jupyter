# Name: Abhinav Gadekar
# PRN: 260840128003

from pyspark.sql import SparkSession

spark = SparkSession. \
    builder. \
    enableHiveSupport(). \
    appName('Demo'). \
    master('local[*]'). \
    getOrCreate()

sc = spark.sparkContext

print(sc.textFile("file:///home/talentum/Downloads/complete_shakspeare.txt")\
.flatMap(lambda line: line.split())\
.map(lambda word: (word,1))\
.reduceByKey(lambda x,y: x+y)\
.take(5))




 
# talentum@talentum-virtual-machine:/opt/spark3/bin$ ./spark-submit /home/talentum/test-jupyter/P2/M2/SM4/PySpark_assignment_1.py  

 