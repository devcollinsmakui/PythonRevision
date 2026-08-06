import datetime

def countdown(n):
    if n<= 0:
        print("Done!")
    else:
        print(n)
        countdown(n - 1)

countdown(10)

def factorial(n):
    #Base case
    if n==0 or n==1:
        return 1
    else:
        return n * factorial(n-1)

print(factorial(5))

def fibonacci(n):
    if n<=1:
        return n
    else:
        return fibonacci(n-1)+fibonacci(n-2)

print(fibonacci(7))

x = datetime.datetime.now()
print(x.year)
y = datetime.datetime(2020, 5, 17)
print(y.strftime("%a"))
nums = [222,12,31,69,43]
mn = min(nums)
mx = max(nums)

print(mn)
print(mx)

#TRY... EXCEPT

try:
    print("Hey Hey")
except NameError:
    raise NameError("Error happened")
except:
    raise Exception("Error happened")
else:
    print("Run successfully")
finally:
    print("Process terminated")