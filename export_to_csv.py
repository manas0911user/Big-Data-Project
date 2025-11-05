import happybase
import csv

connection = happybase.Connection('localhost')
table = connection.table('smartphone')

with open('smartphone_data.csv', 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(['brand', 'price', 'ram', 'storage', 'screen_size', 'battery', 'sim_type', 'date'])
    for key, data in table.scan():
        row = {k.decode().split(':',1)[1]: v.decode() for k, v in data.items()}
        writer.writerow([
            row.get('brand', ''),
            row.get('price', ''),
            row.get('ram', ''),
            row.get('storage', ''),
            row.get('screen_size', ''),
            row.get('battery', ''),
            row.get('sim_type', ''),
            row.get('date', '')
        ])
print("✅ Exported smartphone_data.csv successfully.")
