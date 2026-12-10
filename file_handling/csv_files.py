import csv
with open (r"D:\Python Training\file_handling\students.csv",newline='') as csvfile:
    data = csv.reader(csvfile, delimiter=',')#if file comma separated then use delimeter (',')
    #if file is tab separated then use delimeter ('/t')
    for row in data:
       print(' '.join(row))