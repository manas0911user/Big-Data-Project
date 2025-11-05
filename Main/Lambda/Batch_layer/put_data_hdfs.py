import requests
import os

def store_data_in_hdfs(local_path, hdfs_path, namenode='localhost', port=50070):
    """
    Upload file to HDFS using WebHDFS REST API
    """
    try:
        # Read local file
        with open(local_path, 'rb') as f:
            data = f.read()
        
        # WebHDFS PUT request
        url = f"http://{namenode}:{port}/webhdfs/v1{hdfs_path}?op=CREATE&overwrite=true"
        
        response = requests.put(url, data=data)
        
        if response.status_code in [200, 201]:
            print(f"✓ Successfully uploaded {local_path} to {hdfs_path}")
            return True
        else:
            print(f"✗ Error uploading file: {response.status_code}")
            return False
            
    except Exception as e:
        print(f"✗ Error: {e}")
        return False

# Test function
if __name__ == "__main__":
    store_data_in_hdfs("/tmp/test.txt", "/user/manas/test.txt")    
