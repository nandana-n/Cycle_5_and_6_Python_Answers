import time
from datetime import datetime

now = datetime.now()

print("a) Current date and time:", now.strftime("%d-%m-%Y %H:%M:%S"))
print("b) Current year:", now.year)
print("c) Month of the year:", now.strftime("%B"))
print("d) Week number of the year:", now.strftime("%U"))
print("e) Weekday of the week:", now.strftime("%A"))
print("f) Day of the year:", now.strftime("%j"))
print("g) Day of the month:", now.day)
print("h) Day of week (Monday = 0):", now.weekday())
print("Current local time:", time.strftime("%H:%M:%S"))
