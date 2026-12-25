# # a=3
# # b=3
# # x=a+b
# # print(x)
# # print(a+b)

# # class solution:
# #     def bfs(graph,source,dist):
# #         queue=deque([(source,0)])
# #         visited={source}



# from functools import cache
# class Solution:
#     def minimumChanges(self, s: str, k: int) -> int:
#         n=len(s)
#         @cache
#         def getcost(a,b):
#             ln=b-a+1
#             mincost=float("inf")
#             for i in range(1,ln):
#                 if ln%i!=0:
#                     continue
#                 coat=0
#                 for j in range(i):
#                     l=j+a
#                     r=l+((ln//i)-1)*i
#                     while l<r:
#                         if s[l]!=s[r]:
#                             coat+=1
#                         l+=i
#                         r-=i
#                 mincost=min(coat,mincost)
#             return mincost
#         @cache
#         def solve(s,q,k):
#             if k==0:
#                 if q==len(s):
#                     return 0
#                 return float("inf")
#             if k>n//2:
#                 return float("inf")
#             mincost=float("inf")
#             for i in range(q+1,len(s)):
#                 rem=solve(s,i+1,k-1)
#                 if rem==float("inf"):
#                     continue
#                 mincost=min(mincost,getcost(q,i)+rem)
#             return mincost
#         return solve(s,0,k)   

# def solve(a):
#     if a<4:
#         return False
#     for i in range(2,a):
#         if a%i==0:
#             return True
#     return False
# t=int(input())
# for _ in range(t):
#     n=int(input())
#     user=set()
#     arr=[]
#     for i in range(1,n+1):
#         for j in range(1,n+1):
#             if solve(i*j) and j not in user:
#                 arr.append((j,i))
#                 user.add(j)
#                 break
#         else:
#             break
#     if len(arr)!=n:
#         print(-1) 
#     else:
#         print(*(j for j,i in arr))

# t=int(input())
# for _ in range(t):
#     n=int(input())
#     height=list(map(int,input().split()))
#     left=[]
#     right=[]
#     m=max(height) 
#     f=Counter(height)
#     for i in range(len(sorted(f))):
#         if height[i]==m:
#             left.append(height[i])
#             f[height[i]]-=1
#         else:
#             left.append(height[i])
#             f[height[i]]-=1
#             if f[height[i]] >0:
                
#                 right.append(height[i])
#                 f[height[i]]-=1
#     left.sort()
#     right.sort(reverse=True)
#     res=left+right
#     print(len(res))
#     print(*res)


# from collections import Counter
# t=int(input())
# for i in range(t):
#     n=int(input())
#     arr=list(map(int,input().split()))
#     l,r=[],[]
#     f=Counter(arr)
#     m=max(arr)
#     for i in sorted(f):
#         l.append(i)
#         f[i]-=1
#         if i!=m and f[i]>0:
#             r.append(i)
#             f[i]-=1
#     res=len(l)+len(r)
#     for x in f:
#         while f[x]>0:
#             l.append(x)
#             f[x]-=1
#     l.sort()
#     r.sort(reverse=True)
#     print(res)
#     print(*(l+r))

# class solution:
#     def __init__(self,n):
#         self.p=[i for i in range(0,n)]
#         self.rank=[0]*n
#     def find(self,x):
#         if x==self.parent[x]:
#             return x
#         self.parent[x]=self.find(self.parent[x])
#         return self.parent[x]
#     def union(u,v):
#         pu=self.find(u)
#         pv=self.find(v)
#         if pu==pv:
#             return 
#         if self.rank[pu]<self.rank[pv]:
#             self.parent[pu]=pv 
#         elif self.rank[pu]>self.rank[pv]:
#             self.parent[pv]=pu
#         else:
#             self.parent[pv]=pu
#             self.rank[pu]+=1


# t=int(input())
# for _ in range(t):
#     n,x=map(int,input().split())
#     arr=list(map(int,input().split()))
#     arr.insert(0,x)
#     res=[]
#     for i in range(len(arr)):
#         q=max(arr[:i+1])*i
#         res.append(q)
#     print(res)
    

# class student:
#     def __init__(self,name:str,age:int)->None:
#         print("this is a constructor or also an intializer")
#         self.name=name
#         self.age=age        
#     def show(self)->None:
#         print("my name is ",self.name, "and age is", self.age)
#     def get_ae(self)->int:
#         print(self.age)
# s1=student(str(input()),int(input()))
# print(s1)
# s1.show()
# s1.get_ae()


# class Movie:
#     def __init__(self,movies_name:str,total_seats:int,ticket_price:int):
#         self.movie_name=movies_name
#         self.total_seats=total_seats
#         self.ticket_price=ticket_price
#         self.booked_seats=0          
#     def book_ticket(self,num_ticket:int):
#         if num_ticket<=self.total_seats-self.booked_seats:
#             self.booked_seats+=num_ticket
        
#             print(num_ticket*self.ticket_price)
#         else:
#             print("sorry,not enough seats available")
#     def status(self):
#         booked=self.total_seats-self.booked_seats
#         print(self.movie_name)
#         print(booked)
#         print(self.booked_seats)
# movie=Movie("joker",100,499)
# movie.status()
# movie.book_ticket(70)
# movie.status()
# movie.book_ticket(70)




# class Animal:
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
#     def eat(self):
#         print("i am eating")
#     def sleep(self):
#         print("i am sleeping")
# class Dog(Animal):
#     def __init__(self,name,age,breed):
#         super().__init__(name,age)
#         self.breed=breed
#     def bark(self):
#         print("i am WOOF WOOF")
#     def dis(self):
#         print(f"name is {self.name} and age is {self.age} and breed of {self.breed}")
# class Cat(Animal):
#     def __init__(self,name,age,breed):
#         self.breed=breed
#         super().__init__(name,age)
#     def meow(self):
#         print("i am MEOW MEOW")
#     def displ(self):
#         print(f"name is {self.name} and age is {self.age} and breed of {self.breed}")
# dog=Dog("doggy",3,"labra")
# dog.bark()
# dog.eat()
# dog.sleep()
# dog.dis()
# cat=Cat("tony",1,"shitzu")
# cat.meow()
# cat.eat()
# cat.sleep()
# cat.displ()

# class Bank:
#     def __init__(self,name:str,balance:int):
#         self.name=name
#         #to make private attribute add __ double underscore 
#         self.__balance=balance
#     def getter(self):
#         print(f"balance={self.__balance}")
#     def deposit(self,amount:int):
#         self.__balance+=amount
#         print(f"the new __balance is :{self.__balance}")
#     def withdraw(self,amount):
#         if amount>=self.__balance:
#             print(f"not enough money")
#         else:
#             self.__balance-=amount
#             print(f"new __balance={self.__balance}")
# acc=Bank("ARYAN",10473)
# acc.deposit(3000)
# # acc.name="adyasha"
# # acc.balance=1000000
# acc.withdraw(220)   
# acc.getter()     




# from abc import ABC, abstractmethod
# class Shape:
#     @abstractmethod
#     def area(self):
#         pass
#     @abstractmethod
#     def perimeter(self):
#         pass
# class Circle(Shape):
#     def __init__(self,radius):
#         self.radius=radius
#     def area(self):
#         print(self.radius*self.radius*3.1415)
#     def perimeter(self):
#         print(2*(self.radius)*3.1415)
# rec=Circle(5)
# rec.area()
# rec.perimeter()

class Teaacher:
    def __init__(self,name:str):
        self.__name=name #private attribute
    def getter(self):
        return self.__name
    def teach(self,s:"Salute"):
        print(f"{self.__name} is teaching {s.getter()}")
class Salute:
    def __init__(self,name:str):
        self.__name=name
    def getter(self):
        return self.__name

t=Teaacher("tripathi")
s=Salute("bhootnike")
t.teach(s)
