#csv means Comma Separated Values, allows to store multiple information in a single file, each line is a record and each record has fields separated by commas

with open("students.csv") as file : 
    for line in file : 
        row = line.rstrip().split(",")                  #split the line into a list of fields using comma as separator
        print(f"{row[0].strip()} is in {row[1].strip()}")                   #print the first field and second field of each record