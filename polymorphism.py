#  # abstraction  

# from abc import ABC, abstractmethod

# class abstract(ABC):
#     #decorater 

#     @abstractmethod
#     def perimeter(self):
#         pass


#     @abstractmethod
#     def area(self):
#         pass


# class square:
#     def __init__(self , sides):
#         self.sides = sides

# class circle(abstract):
#     def __init__(self, radius):
#         self.radius = radius

# obj = circle(6)

# dunder methods 
# class animal:
#     def __init__(self , name , age):
#         self.name = name
#         self.age = age

#     def __str__(self):
#         return f"heloow how are you {self.name}"

#     def __add__(self, other ):
#         sum = 0
#         for i in other:
#             sum = sum+ i.age

     

#         return  f" your sum of ages are { self.age + sum}"

# obj = animal(" dogesh" , 12)
# obj2 = animal(" crockodile", 34)
# obj3 = animal("cat" , 2)

# print(obj + (obj2,obj3))
        
# decorater 

# def decorate(func):
#     def wrapper():
#         print(" i am initializaing firsr")
#         func()
#         print(" no in last ")
#     return wrapper





def decorate(func):
    def wrapper(*args , **keargs):
        print(" your addition is ")
        func(*args,**keargs)
        print(" thanks")
    return wrapper


@decorate
def add( a , b , c , d):
    print( f" answer is { a+b + c +d} ")

add( 4 , 5 , 3 ,5)

# args and keargs

# def addition(*args):
#     sum = 0
#     for i in args:3
#         sum = sum + i

#     print(sum)

    


# addition(2,2,2,2,2,2,2,2)

# ke args
# def information(**kerags):
#     print(" information is  \n\n")
#     for i in kerags:
#         print(f" {i} : { kerags[i]}")





# information(name = " Muhammad" , age = 22 , course = " AI/ML")

# l = []

# for i in range(1,21):
#     if i %2==0:
#         l.append(i)

# print(l)

# m = [ i for i in range(1 ,21) if i %2==0]
# print(m)

# M = { i : i**2 for i in range(1,21) }
# print(M)

# addition = lambda a,b :a+b
# print(addition(12,13))

def even(x):
    if x %2 == 0:
        return True
    else:
        return False 

a = [ 1,2,3,4,5]

result = filter(even , a)
print(list(result))
