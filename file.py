import csv

def save_to_file(file_name, jobs):
    file = open(f"{file_name}.csv", "w",encoding="utf-8-sig", newline="")
    writer = csv.writer(file)
    # 헤더 작성
    writer.writerow(["Title", "Name", "Price", "Link"])
    
    for job in jobs:
        writer.writerow([
            job['title'], 
            job['name'], 
            job['price'], 
            job['link']
        ])
        
    file.close()

            
        