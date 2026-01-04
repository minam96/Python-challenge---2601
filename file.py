def save_to_file(file_name, job):
    file = open(f"{file_name}.csv", "w")
    file.write("Position, Company, Location, ULR\n")
    
    for job in jobs:
        file.wirte(
            f"{job['position']},{job['company']},{job['location']},{job['link']}\n"
            )
        
    file.close()
    
            
        