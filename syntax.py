import sys
import random

# Output
print("Hello there!")
# print(sys.version)

# block scope - indentation
x = 5
y = 8
if x>y:
    print("X is greater")
else:
    print("Y is greater")

a,b = 4,2
print(b,a)
print("I am", "Very old")

"""
This is
a multiline comment
"""
x=str(4)
print(x+"hey")
print(type(x))
print(type(y))

#Print random number
print("Random number:")
print(random.randrange(1,10))

#strings
mystr = """
------------------------------------------
STRINGS
------------------------------------------
"""
print(mystr)
a = "hello"
print(a[1])
print(len(a))

# for x in a:
#     print(x)

txt = "The best things in life are free"

print("best" in txt)
val = "prank"

if val in txt:
    print("'"+val+"'", "is present in","'"+txt+"'")
else:
    print("'"+val+"'", "is absent in","'"+txt+"'")

print("'"+val+"'", "NOT IN TXT: ", val not in txt)

#SLICING
print("--SLICING--")
# start_index:end_index
print(txt[4:7])
# Slice from the start
print(txt[:7])
# slice to the end
print(txt[4:])
#negative indexing
print(txt[-4:])
print(txt.upper())
print(txt.lower())
w="  white space  "
print(w)
print(w.strip())
print(w.replace("e","o"))
print(w.split(" "))
print(f"I am {b**4:.2f}")

mystr = """
------------------------------------------
OPERATORS
------------------------------------------
"""
print(mystr)
m = 15
n = 4
print(m+n)
print(m-n)
print(m*n)
print(m%n)
print(m/n)
print(m//n)
print(m**n)

w = "WEEKEND" if n>5 else "Workday"
print(w)
print(n>0 and n<5)
print(not(n>0 and n<5))

x=["mak","collins"]
y=["mak","collins"]
z=x

print("Identity operators")
print(x is y)
print(x is z)
print(x==y)
mystr = """
------------------------------------------
LISTS
------------------------------------------
"""
print(mystr)
fruits = ["mango","apple",40,38,"apple","orange"]
print("banana" not in fruits)
print("banana" in fruits)
print(fruits)
anotherlist = list(("watermelon","cassava","sugarcane"))
print(anotherlist)
# anotherlist[0:3] = ["pepper","lemon"]
anotherlist.insert(2, "pineapple")
print(anotherlist)
anotherlist.append("orange")
print(anotherlist)
fruits.extend(anotherlist)
print(fruits)
fruits.remove(40)
print(fruits)
fruits.pop()
print(fruits)
fruits.pop(2)
print(fruits)
del fruits[-1]
print(fruits)
# anotherlist.clear()
# print(anotherlist)
# del fruits
for x in fruits:
    print(x)
#With their index numbers
for i in range(len(fruits)):
    print(f"Item {i+1}: {fruits[i]}")

i=0
print("\n--WHILE LOOP--")
while i<len(anotherlist):
    print(f"IT_{i+1}: {anotherlist[i]}")
    i = i+1

#LIST COMPREHENSION
print("\n--LIST COMPREHENSION--")
[print(x) for x in fruits]

#USE LIST COMPREHENSION TO FILTER
newlist = [x for x in fruits if "l" in x]
print(newlist)
newlist = [x for x in fruits if x != "apple"]
print(newlist)