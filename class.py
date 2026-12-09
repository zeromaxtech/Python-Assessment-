   #nums = [8,9,95,24,54]
#print(nums[2:3:4]

#List comprehension
#1) output expr
#2)input sequence
#3) predicate  

"""
nums = [8,9,95,24,54]
even = [num for num in nums if num%2==0]
print(even)
"""
"""
names = ["nikhil","ajay","vijay"]
oddnames=[name for name in names if len(name)%2==1]
print(oddnames)
"""
"""  
L=[1,2,3,4,5,6,7,8,9]
for i in range(1, 4):
L[i - 2] = L[i]
for i in range(0,4):
    print(L[i],end = " ")
"""
"""
L= [1,2,3,4,5,6,7,8,9]
L1= ['a','hi',4512]
L.append(L1)
print(len(L))
L.extend(L1)
print(len(L))
"""
"""
n1=["python","java","c++","ruby"]
n2  = n1 
n3= n1[ : 2]
n2 [0] = "javascript"
n3 [1] =  "html"
s=10
for i in (n1,n2,n3):
    if i[0] == "python":
        s+=1
        if i[1] == "python":
            s +=2
print(s)
"""

"""
t=[1,34,453,43,23]
del(t)
print(t)

nums=[1,2,3,4,5,6,7,8,9]
print(nums[2:8:2])
print(nums[-8:-1:2])

"""
"""
nums = (8,9,95,24,54)
even =tuple(num for num in nums if num%2==0)
print(even)


nums = list(map(int, input().split()))
res =[]
for num in nums:
    if

num = list(map(int,input().split()))
even = [num for num]

nums = list(map(int, input().split()))
low,high = list(map(int , input().spilt()))
prod = 1
for num in nums:
    if num>=low and num<=high:
        prod *= num
print(prod)  
 rows = int(input("rows:"))
 cols = int(input("cols:"))
 mat = [[0]*cols for _ in range (rows)]
 for i in range (rows):
     for j in range (cols):
         mat[i][j] = int(input())
print(mat)
""" 

"""
given array of int of length n to find run sum of each element of given array
running sum of i^th element is sum of all elements till i^th index from begging 


arr = [4,0,2,-3,1,8]
res = []
for i in range (1,len(arr)+1):
    res.append(sum(arr[:i]))
print(res)

to find out the min num of steps to make arr strictly increasing 


arr = [1,5,2,4,3,11,10,12]
arr = [1,2,3,4,5,15,101,9]
totSteps = 0
for i in range (1,len(arr)):
    if (arr[i]< arr[i-1]):
        act = arr[i-1]+1
        steps = act - arr[i]
        totSteps += steps
        arr[i] = act  
print(totSteps)

arr = [2,4,7,1,2,3,6,8,7]
longest = 1
curr = 1
for i in range(1,len(arr)):
    if(arr[i]>arr[i-1]):
        curr += 1
        longest = max(longest,curr)
    else:
        curr = 1
print(longest)

"""
"""

SET METHODS
add()
update()
copy()
clear()

remove()
pop()
discard()
difference()
difference update()
symmetric difference()
symmetric difference update()


a = {1,2,3,4,5}
b = {4,5,6,7,8}
print(a.difference(b))
print(a-b)

Operation on set
membership in tuple 
Equal 
subset,
superset
union 
difference

fronzen set 
it is immutable set
a= fronzenset([1,2,3,4,5])
print(a)

dictonary stores th values and won't store duplicate


def Primeornot(n):
    for i in range (2, n):
        if n%i == 0:
            return False
    return True
print(Primeornot(3))
print(Primeornot(10))   
   
def Primeornot(n):
    count = 0
    for i in range (2, n):
        if n%i == 0:
            count += 1
    if count == 0:
        return True
    return False
print(Primeornot(3))
print(Primeornot(10))   


def coutnDigit(n):
    count = 0
    while n>0 :
        n = n//10
        count +=1
    print(count)
coutnDigit(1234)


def digitsum(n):
          sum = 0
          while n>0:
            last = n%10
            sum += last
            n = n//10
          print (sum)
digitsum(1234)


def reverse(n):
    rev = 0
    while n>0:
        last = n%10
        rev = rev*10 + last
        n = n//10
    print(rev)
reverse(213)

def naturalSUm(n):
    sum = 0         
    for i in range (1,n+1):
        sum += i
    print(sum)
naturalSUm(5)

def factorial(n):
    if n==0 or n==1:
        return 1
        ans = n*factorial(n-1)
        return ans
print(factorial(5))
print(factorial(3))


def naturalSum(n):
    if n== 1:
        return 1
    ans = n + naturalSum(n-1)
    return ans
print(naturalSum(5))

def printnatural(n):
    if n==1:
        print(1)
        return
    printnatural(n-1)
    print(n)
printnatural(5)

def fib(n):
    if n==0 :
      return 0
    if n==1:
      return 1 
    return fib(n-1) + fib(n-2)
print(fib(4))

def product(a,b,c=1,d=1):
    res = a*b*c*d
    return res
print(product(1,2,3))
print(product(1,2))
    
def product(**args):
    print(args)
    res = 1
    for val in args.values():
        res *= val
    return res
print(product(a=1,b=2,c=3))
print(product(a=1,b=2))

 def product(*args):
    print(args)
    res = 1
    for val in args:
        res *= val
    return res
print(product(1,2,3))
print(product(1,2))   

def digitsum(num):
    if num == 0:
        return 0
    return num%10 + digitsum(num//10)
print(digitsum(1234))


notes:
types of recursion :
head, tail, linear,tree

def fun(n):
    if(n==0):
        return 0
        return n%10 + fun(n//10)
print(fun(1234))

def fun(n):
    if(n==0):
        return 0
    print(n)
    fun(n-1)
    print(n)
fun(5)

def func(n):
    if n==0:
        return
    print(n)
    func(n+1)
    print(n)
func(1)


write a program to verify the given array is sorted or not by using recurtion
write a progra to find digital sum of the given number
 """

"""
Object oriented prograaming
class
paradigm is a style o writing a prgram, there a different types of paradigm:
procedural orentiated : it supports only procedure .
functional orientated: in each and everything is represented as function, or known as modular programming.
object orientated: everything is in objects.it used implement real time scenriao
it is blue print object or real time entity.

class Laptop:
    brand =  'dell'
    processor = 'i5_10th_Gen'
    cost = '₹50000'
    memory = '8GB'
    space = '512GB SSD'
    os  = 'Windows 11'
    def browse(self):
        print("it helps to browse the web")
    def capture():
        print("the laptop allows to acapture photos and videos")
Lap=Laptop()
print(Lap.brand)
print(Lap.processor)
print(Lap.cost)
print(Lap.memory)
print(Lap.space)
print(Lap.os)
Lap.browse()

encapsulation; it is ablity of different enties into one entity

class Student:
    def_int_(self,name,branch):
        self.name = name
        self.branch = branch
        self.password = "pass"
    def study(self,hours) :
        print(self.name, "studies",hours,"hrs a day")
    def play(self,game):

        print(self.name,'plays',game,'daily in evening')
s1 = Student('Nike':'CSD')
print(s1.name)
print(s1.branch)
s1.study(8)

class grandparents:
    house = "duplex house"
    land = "scares"
    gold = "500grms"
    def  Walkstyle(self):
        print("Walks slowly with stick ")
    def speak(self):
        print("speaks with everyone")
    def 

class Developer: 
        print("login written by devloper") 
class Developer 2:
    def camera(self):
        print("camera written by devloper 2")
    def video(self):
        print("video written by devloper 2")
class Team(Developer,Developer2):
  
del _init_(self,name,acNum,amount,bankName):
    self.name = name
    self.acNum = acNum
    self.balanace =amount
    self.bankName = bankName
    self.investment = 0
    print(self.bankName,"account is created in name of ",self.name)
def deposit(self,amount):
    self.balance += amount
    print("amount of "+str(amount)+"withdrawn from "+self.name"account")
    from     
"""
