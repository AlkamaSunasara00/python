# Count positive numbers in a list

# numbers = [1 , 2, 3, -3, -1, 0, 8, -9]

# positive_numbers = 0

# for num in numbers:
#     if num>0 :
#         positive_numbers += 1
# print("positive numbers:",positive_numbers)







# Sum of even numbers from 1 to n

# n=10
# sum_even=0

# for i in range(1,n+1):
#     if i%2==0:
#         sum_even += i
# print("sum of even numbers from 1 to",n,"is:",sum_even)








# Multiplication table of a given number with skipping 5th multiple

# num=7
# for i in range(1, 11):
#     if i==5:
#         continue
#     print(num, "x", i, "=", num * i)




# Reverse a string


# input_str= "Python"

# reversed_str=""

# for char in input_str:
#     reversed_str= char + reversed_str

# print("Reversed string:",reversed_str)



# find the firs non repeated character

# input_str="teeteradsads"

# for char in input_str:
#     print(char)
#     if input_str.count(char)==1:
#         print("char is :",char)
#         continue





# factorial of a number

# number =5

# factorial=1

# for i in range(1,number+1):
#     factorial *= i
# print("factorial of",number,"is:",factorial)


# while number>0:
#     factorial *= number
#     number -= 1

# print("factorial :",factorial)




# input validation


# while True:
#     number=int(input("Enter a value b/w 1-10: "))
#     if 1<=number<=10:
#         print("Thanks for entering a valid number:",number)
#         break
#     else:
#         print("invalid input. Please try again.")





# check if a number is prime


# number=23

# is_prime= True

# if number>1:
#     for i in range(2,number):
#         if (number%i)==0:
#             is_prime=False
#             break
# print("is prime:",is_prime)




# find duplicates in a list and print duplicate


# items=["apple","banana","orange","grape","banana","kiwi","kiwi"]

# unique_items=set()

# for item in items:
#     if item in unique_items:
#         print("Duplicate item found:",item)
#         continue
#     unique_items.add(item)




# import time

# wait_time=1
# max_retries=5
# attemts=0


# while attemts <max_retries:
#     print("Attempt",attemts+1,"- waiting time",wait_time)
#     time.sleep(wait_time)
#     wait_time *= 2
#     attemts += 1




# num=[1,2,3,4,5,6,7,8,9,10]

# for i in range(1,11):
#     print(i,end="")



# for i in range(1,21):
#     if i % 2 == 0:
#         print(i , end="")
    

# n= int(input("enter n: "))
# i=1
# total=0

# while i<=n:
#     total+=i
#     i+=1

#     print("sum =",total)


# num= int(input("enter num: "))


# for i in range(1,11):
#     if i==5:
#         continue
#     print(f"{num} x {i} ={num*i}")


# num=5
# fact=1

# while num>0:
#     fact *= num
#     num-= 1
#     print("factorial of {num} is",fact)


# word="hello"
# ch=""

# for i in word:
#     ch = i + ch
# print(ch)


# text = "hello"
# rev = ""

# for ch in text:
#     rev = ch + rev   # prepend char

# print("Reversed string:", rev)



# num = int(input("enter number : "))
# count=0

# while num>0:
#     count +=1
#     num //=10

# print("Digits Count :",count)


# fruits = ["apple", "banana", "mango", "grapes"]

# for i in fruits:
#     print(i)
    


rows = 5

for i in range(1,rows+1):
    for j in range(i):
        print("*",end="")
    print()    