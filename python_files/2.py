with open("text.txt", "r") as file:
    lines = file.readlines()

with open("error_log.txt", "w") as output:
    for line in lines:
        if "ERROR" in line:
            output.write(line)
     
 