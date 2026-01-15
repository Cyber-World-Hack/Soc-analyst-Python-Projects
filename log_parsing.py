#log parsing 

#if log ="192.168.1.10 - userA - LOGIN SUCCESS - 2025-01-10"

#Method-1
import re

log ="192.168.1.10 - userA - LOGIN SUCCESS - 2025-01-10"

parts = log.split(" - ")

print("Split parts:", parts)

ip = parts[0]
user = parts[1] 
action = parts[2]
date = parts[3]

print("IP Address:", ip)
print("User:", user)
print("Action:", action)
print("Date:", date)




