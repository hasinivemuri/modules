#MODULES

'''def greetings(name):
    print("welcome",name)'''


'''a=4
b=6
c=a+b
print("the sum is",c)'''


'''d={"idnos": [20,30,40],
   "names": ["charan","harsha","aditya"],
   "marks":[60,70,80]}'''

'''if __name__=="__main__":
    a=[10,20,30,40,50]
    a.extend("code")
    print(a)'''

'''def dummy():
    if __name__=="__main__":
        print("this program is script")
    else:
        print("this program is module")
dummy()'''

#Math Module:

'''import math
print(math.pi)
print(math.pi*5)
print(math.sqrt(2))
print(math.log(2))
print(math.tan(45))
print(math.sin(30))
print(math.cos(60))
print(math.pow(2,4))
print(math.ceil(5.8))
print(math.floor(2.6))'''


#System(sys) Module:

'''import sys
print(sys.path)

for i in sys.path:
    print(i)

print(sys.version)'''

#OS Module

'''import os
print(os.path)
print(os.getcwd())
print(os.listdir())
print(os.mkdir("june 3"))'''

#RANDOM MODULE
#SAMPLE

'''import random
a=random.sample(range(20,40),5)
print(a)'''

#randint()
'''import random
a=random.randint(30,50)
print(a)'''  #only one number is printed from 30-50 (50 is also inc)

#choice()
'''import random
a=[10,30,50,20,60,70]
b=random.choice(a)
print(b)'''

#TASK (Dice code)
'''import random
while True:
    input("Enter the roll of dice")
    a=random.randint(1,6)
    print(a)
    option=input("roll again? (y/n)")
    if option=="y":
        continue
    elif option=="n":
        break'''

#CALENDER MODULE

'''import calendar
year=2026
month=9
print(calendar.month(year,month))'''

'''import calendar
year=2026
print(calendar.calendar(year))'''

'''import calendar
year=int(input("enter the year"))
month=int(input("enter the month"))
print(calendar.month(year,month))'''

#date & time
'''from datetime import date
a=date.today()
print(a)'''

'''import datetime
a=datetime.datetime.now()
print(a)'''

'''import time
a=time.time()
print(a)

b=time.localtime(a)
print(b)

print(f"today date is {b.tm_mday}-{b.tm_mon}-{b.tm_year}")
print(f"time is {b.tm_hour}: {b.tm_min} : {b.tm_sec}")'''

#TASK

'''import random
import time
for i in range(10):
    a=random.randint(1000,9999)
    print(a)
    time.sleep(2)'''



