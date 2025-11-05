import requests

def consum_hdfs(hdfs_path, namenode='localhost', port=50070):
    """
    Read file from HDFS using WebHDFS REST API
    """
    try:
        url = f"http://{namenode}:{port}/webhdfs/v1{hdfs_path}?op=OPEN"
        
        response = requests.get(url, allow_redirects=True)
        
        if response.status_code == 200:
            print(f"✓ Successfully read {hdfs_path} from HDFS")
            return response.content
        else:
            print(f"✗ Error reading file: {response.status_code}")
            return None
            
    except Exception as e:
        print(f"✗ Error: {e}")
        return None

# Test function
if __name__ == "__main__":
    data = consum_hdfs("/user/manas/test.txt")
    if data:
        print(data.decode('utf-8'))
