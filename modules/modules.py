#modules
# modules are classified into two types -:

# built in modules
# math module - it provides collection of math functions which is used to perform mathematical operations
import math
# a = math.factorial(5)
# print(a)

# b = math.sin(90)
# print(b)
#
# c = math.ceil(10.5)
# print(c)
#
# d = math.floor(10.5)
# print(d)

# help(math)

#find the area of a circle
# r = int(input("Enter the radious"))
# area = math.pi * r ** 2
# print(math.ceil(area))


# time module - provide functions for working with time related data
import time
# l = time.localtime()
# print("Year=", l.tm_year)
# print("month=",l.tm_mon)
# print("day=", l.tm_mday)
# print("weekday=", l.tm_wday)
# print("yearday=", l.tm_yday)

# b = time.asctime()
# print(b)

#sleep - it is used to add a delay in the execution of program
# print("Hellooo")
# time.sleep(10)
# print("oodiko")

#strtime()
# %A : day , B : month , d : date, D : complete date, Y : year
# M : min, S : sec, H : hour, m : month
# a = time.strftime('%A')
# print(a)
# a = time.strftime('%B')
# print(a)
# a = time.strftime('%d')
# print(a)
# a = time.strftime('%D')
# print(a)
# a = time.strftime('%Y')
# print(a)
# a = time.strftime('%M')
# print(a)
# a = time.strftime('%H')
# print(a)
# a = time.strftime('%m')
# print(a)


# datetime module
# #### python Datetime module supplies classes to work with date and time
# #### these classes provide a number of functions to deal with date and time
# #### and time intervals

import datetime
# year = int(input("Enter the year"))
# month = int(input("Enter the month"))
# day = int(input("Enter the day"))
# mydate = datetime.date(year, month, day)
# print(mydate)
# print(type(mydate))

# today - fetches today's date
# today = datetime.date.today()
# print(today)
#
# print("Current year", today.year)
# print("Current month", today.month)
# print("Current day", today.day)

# now - shows both date and time
# today = datetime.datetime.now()
# print("Current date and time is", today)

#timedelta
# from datetime import timedelta
# d = datetime.date.today()
# d += timedelta(days=20)
# print(d)



# random modules
###### it is used to generate random numbers or data
import random
# l = [1, 2, 3, 4]
# print(random.choice(l))
#
# #randint - random intergers between the given range
# d = random.randint(1, 4)
# print(d)

#uniform - used to return random float numbers from the given range
# print(random.uniform(1, 10))

#shuffle - used to
# l = [1, 2, 3]
# random.shuffle(l)
# print(l)

# calendar module - it works with calender classes and functions
# import calendar
# year = int(input("Enter the year"))
# month = int(input("Enter the month"))
# a = calendar.month(year, month)
# print(a)

# b = calendar.calendar(year)
# print(b)

# c = calendar.isleap(year)
# print(c)

# d = calendar.TextCalendar(calendar.SUNDAY)
# print(d.formatyear(year))


# os module
#####used to interact with the operating system
import os
#getcwd - used to get the current working path
cwd = os.getcwd()
print(cwd)

#mkdir - used to create new directory with specified numeric mode
# os.mkdir(r'C:\Users\HP\PythonProj\pythonProject\newdir') # r stands for raw string used to remove special character from path
# print("Directory created")
# dir = input("Enter the directory name")
# os.mkdir(fr'C:\Users\HP\PythonProj\pythonProject\{dir}') #f stands for taking substituting variables in string
# print("Directory created successfully")

#listdir() -
# li = os.listdir(r'C:\Users\HP\PythonProj\pythonProject')
# print(li)

#rmdir() - used to remove empty directory
# os.rmdir(r'C:\Users\HP\PythonProj\pythonProject\newdir')
# print("directory removed successfully")

# remove() - used to remove file path
# remove(file path to be deleted)

print(os.name)
# windows NT is microsoft windows personal computer operating system
# NT : new technology

#shutil directory - used to remove directory that contains file
# shutil.rmtree(directory path)



