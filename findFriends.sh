#!/bin/bash
set -e

# Step 1: Create the HDFS input directory
hdfs dfs -mkdir -p /user/student/findFriends/input

# Step 2: Upload the dataset
hdfs dfs -put -f sample.txt /user/student/findFriends/input/

# Step 3: Remove the previous output directories
hdfs dfs -rm -r -f /user/student/findFriends/output
rm -rf findFriends_output

# Step 4: Run Hadoop Streaming
hadoop jar /home/student/hadoop-3.5.0/share/hadoop/tools/lib/hadoop-streaming-3.5.0.jar \
  -D mapreduce.job.reduces=1 \
  -files mapper.py,reducer.py \
  -mapper "python3 mapper.py" \
  -reducer "python3 reducer.py" \
  -input /user/student/findFriends/input/sample.txt \
  -output /user/student/findFriends/output

# Step 5: Download and display the results
hdfs dfs -get /user/student/findFriends/output findFriends_output
cat findFriends_output/part-00000