#Method -2

#SOC - style regex

#log parsing 

#if log ="192.168.1.10 - userA - LOGIN SUCCESS - 2025-01-10"

import re

log1 ="192.168.15.10 - userA - LOGIN SUCCESS - 2025-01-10"

ip = re.search(r"\d+\.\d+\.\d+\.\d+",log1).group()

print("IP Address:", ip)

user = re.search(r" - (.*?) -",log1).group()

print("USER:", user)

login = re.search(r" - LOGIN (\w+)",log1).group()

print(login)

date = re.search(r"\d{4}-\d{2}-\d{2}", log1).group()

print("Date:", date)