#!/usr/bin/python3
from pyspark.sql import SparkSession

spark = SparkSession. \
    builder. \
    enableHiveSupport(). \
    appName('Demo'). \
    master('local[*]'). \
    getOrCreate()


sc = spark.sparkContext

print(sc.textFile('file:///home/talentum/Test-Sandbox/MR/TestMR/constitution.txt')\
.flatMap(lambda line: line.split())\
.map(lambda word: (word,1))\
.reduceByKey(lambda x,y: x+y)\
.take(5))






# command to execute
#  talentum@talentum-virtual-machine:/opt/spark3/bin$ ./spark-submit /home/talentum/test-jupyter/P2/M3/SM2/removeDupl.py      