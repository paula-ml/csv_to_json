import json
import csv

#make the empty list to put out json in it 
data =[]
#now we will open the file by using with 
with open("students.csv","r") as f :
        reader = csv.DictReader(f)
        # that will give dicts 
        #put each dict in the empty list 
        for row in reader:
            data.append(row)

data = sorted(data , key=lambda x: int(x["score"]),reverse=True)


with open("student.json","w") as file:
      json.dump(data,file,indent=4)


