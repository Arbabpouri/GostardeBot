# import jdatetime, datetime

# a = datetime.date.today()
# b = datetime.datetime.today().time()

# print(a)
# print(b)

# c = datetime.timedelta(hours=11, minutes=3)
# print(c - b)

from datetime import datetime, timedelta

# ساعت اول
time1 = datetime.now()

for i in range(100000000): pass
# ساعت دوم
time2 = datetime.now()

# کم کردن دو ساعت
result = time2 - time1

print(f"ساعت اول: {time1}")
print(f"ساعت دوم: {time2}")
print(f"حاصل: {result}")
