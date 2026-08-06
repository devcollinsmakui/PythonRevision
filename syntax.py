import sys
import random
import project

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
fruits = ["mango","apple",40,38,"apple","Orange"]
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
newlist.sort()
print(newlist)
newlist.sort(reverse=True)
print(newlist)
newlist.sort(key=str.lower)
print(newlist)
newlist.reverse()
print(newlist)
listcopy = newlist.copy()
print(listcopy)
listcopy2 = list(newlist)
# Join lists
#list3 = list1 + list2

#SETS
thisset = {"apple", "banana", "cherry", "apple"}
print(thisset)
thisset = {"apple", "banana", "cherry", True, 1, 2}
print(thisset)
#add item to set
thisset.add("avocado")
print(thisset)

#add sets
tropical = {"papaya","guava"}
thisset.update(tropical)
print(thisset)

#remove item from set
# thisset.remove("bananas")
thisset.discard("passion")
print(thisset)

score = 75

if score >= 90:
  print("Grade: A")
elif score >= 80:
  print("Grade: B")
elif score >= 70:
  print("Grade: C")
elif score >= 60:
  print("Grade: D")
else:
   print("E")

day = 3
match day:
    case 1:
      print("Sunday")
    case 2:
      print("Monday")
    case 3:
      print("Tuesday")
    case 4:
      print("Wednesday")
    case 5:
      print("Thursday")
    case 6:
      print("Friday")
      #default
    case _:
      print("Sarturday")


def sum(x,y):
   print(f"Sum = {x+y}")

sum(2,5)
sum(11,14)

def multiply(x,y):
   return x*y

print(multiply(2,3))

def changecase(func):
   def myinner(*args, **kwargs):
      return func(*args, **kwargs).upper()
   return myinner

@changecase
def greet(gr):
   return f"Hello {gr}"

print(greet("Collins"))

def changecase(n):
   def changecase(func):
    def myinner(*args, **kwargs):
        if n==1:
            return func(*args, **kwargs).upper()
        else:
           return func(*args, **kwargs).lower()
    return myinner
   return changecase

def addgreeting(func):
  def myinner(*args, **kwargs):
    return func(*args, **kwargs) + " Have a good day!"
  return myinner

@changecase(1)
@addgreeting
def greet(gr):
   return f"Hello {gr}"

print(greet("Mak"))

#LAMBDA
x = lambda a,b: a*2+b
print(x(14,1))

print(project.factorial(5))
x=dir(project)
print(x)