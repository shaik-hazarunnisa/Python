try:
    with open("log.txt", "r") as file:
        content = file.read()
        print(content)

except FileNotFoundError:
    with open("error_log.txt", "w") as error_file:
        error_file.write("Error: log.txt file is missing.")