import csv
import os
import statistics

with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sample.csv')) as f:
    file = csv.reader(f)

    header = next(file)
    # print(f"{header[0]} {header[1]}")
    count = 0
    total = 0
    marks = []

    for row in file:
        # print(f"{row[0]} {row[1]}")
        if row[1]:
            count += 1
            total += float(row[1])
            marks.append(float(row[1]))

    avg = total/count
    print(f"Average {avg}")
    print(f"Average {statistics.mean(marks)}")