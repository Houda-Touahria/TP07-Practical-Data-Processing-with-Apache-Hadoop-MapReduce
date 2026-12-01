# TP07 - Practical Data Processing with Apache Hadoop MapReduce

## Environment
- OS: Ubuntu on WSL2
- Hadoop: 3.5.0
- Java: OpenJDK 17
- Python: 3.14

## Project Structure
- data/: Input datasets
- src/: Python Mapper and Reducer scripts
- output/: Local output files
- screenshots/: Execution screenshots

## Tasks
1. HDFS exploration and file upload.
2. WordCount using Hadoop Streaming.
3. Campus Event Analytics:
   - Check-ins by department
   - Event counts by type
   - Late check-ins after 08:15 UTC
4. Optimization experiments:
   - One reducer vs two reducers
   - Combiner
   - Map-only
   - Large input dataset
5. YARN application monitoring.

## Execution
Hadoop services were started using start-dfs.sh and start-yarn.sh.
Python scripts were executed through Hadoop Streaming.
