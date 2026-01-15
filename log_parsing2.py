#Method - 3

import re

log1 ="192.168.15.10 - userA - LOGIN SUCCESS - 2025-01-10"

pattern = r"(\d+\.\d+\.\d+\.\d+) - (.*?) - (LOGIN \w+) - (\d{4}-\d{2}-\d{2})"

match = re.search(pattern,log1)

ip = match.group(1)
username = match.group(2)
action = match.group(3)
date = match.group(4)

print("IP", ip)
print("Username;", username)
print("Action:", action)
print("Date:", date)
