import csv
import os

# Set up the folder paths
data = "./data"
output = "./Task2Output.csv"

# Open the new file
with open(output, mode="w", newline="") as out_csv:
    writer = csv.writer(out_csv)
    
    writer.writerow(["sales", "date", "region"])
    for filename in os.listdir(data):
        
        if filename.endswith(".csv"):
            filepath = os.path.join(data, filename)
            
            # open the current csv file to read
            with open(filepath, mode="r") as in_csv:
                reader = csv.reader(in_csv)
                
                # ignore header row
                next(reader)
                
                for row in reader:
                    product = row[0]
                    price = row[1]
                    quantity = row[2]
                    date = row[3]
                    region = row[4]
                    
                    if product == "pink morsel":
                        clean_price = float(price[1:])
                        total_sales = clean_price * int(quantity)
                        writer.writerow([total_sales, date, region])

print("Formatted Output File created")