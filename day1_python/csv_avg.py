import csv
import statistics

with open('ml-foundations\day1_python\sample.csv') as f:
    file = csv.reader(f)

    header = next(file)
    # print(f"{header[0]} {header[1]}")
    count = 0
    sum = 0
    marks = []

    for row in file:
        # print(f"{row[0]} {row[1]}")
        count += 1
        sum += int(row[1])
        marks.append(int(row[1]))

    avg = sum/count
    print(f"Average {avg}")
    print(f"Average {statistics.mean(marks)}")