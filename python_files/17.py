import csv

status_count = {}
total_time = 0
row_count = 0

try:
    with open("data.csv", "r") as file:
        reader = csv.DictReader(file)

        for row in reader:
            status = row["Status"]
            execution_time = float(row["ExecutionTime"])

            if status in status_count:
                status_count[status] += 1
            else:
                status_count[status] = 1

            total_time += execution_time
            row_count += 1

    average_time = total_time / row_count

    print("Status Counts:")
    for key, value in status_count.items():
        print(key, ":", value)

    print("Average Execution Time:", average_time)

except FileNotFoundError:
    print("CSV file not found")