import re

ip_addresses = set()

with open("logfile.txt", "r") as file:
    for line in file:
        matches = re.findall(r"\b(?:\d{1,3}\.){3}\d{1,3}\b", line)

        for ip in matches:
            ip_addresses.add(ip)

print("Unique IP Addresses:")
for ip in ip_addresses:
    print(ip)