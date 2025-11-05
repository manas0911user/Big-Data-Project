from spark_tranformation import spark_tranform

from save_data_postgresql import  save_data
import os

# Point to your project's config file
HADOOP_CONFIG = os.path.join(os.path.dirname(__file__), '../../config/hadoop/hdfs-site.xml')

# Or use environment variable
os.environ['HADOOP_CONF_DIR'] = '/path/to/Big-Data-Project/config/hadoop'

def batch_layer():
    data = spark_tranform()
    save_data(data)
