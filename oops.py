# class Car:
#     def __init__(self ,userbrand,usermodel):
#         self.brand=userbrand
#         self.model=usermodel

# my_car = Car("Toyota","Corolla")
# print(my_car.brand)
# print(my_car.model)




# class Student:
#     name="Alkama"
#     def __init__(self,fullname):
#         self.name=fullname
#         print("Adding new student in our database")
    

# s1 = Student()
# print(s1.name)



# class Car:
#     color="blue"

# car1=Car()
# print(car1.color)



# class Student:
#     def __init__(self,name,marks):
#         self.name=name
#         self.marks=marks

#     def get_avg(self):
#         sum=0
#         for val in self.marks:
#             sum+=val
#         print("hi",self.name,"your avg score is :",sum/3)

#     @staticmethod
#     def hello():
#         print("hello world")

# s1 = Student("Alkama",[99,98,100])
# s1.get_avg()


# s1.name="ironman"
# s1.get_avg()

# s1.hello()






# class Account:

#     def __init__(self,bal,acc):
#         self.balance=bal
#         self.account_no=acc

#     def debit(self,amount):
#         self.balance-=amount
#         print(amount,"Rs was debited")

#     def credit(self,amount):
#         self.balance+=amount
#         print(amount,"Rs was credited")

#     def get_balance(self):
#         return self.balance
    


# acc1=Account(10000,123)
# acc1.debit(2000)
# acc1.credit(200)
# print(acc1.balance)
# print(acc1.account_no)
# acc1.get_balance()





# class Account:
#     def __init__(self,acc_no,acc_pass):
#         self.acc_no=acc_no
#         self.__acc_pass=acc_pass

#     def reset_pass(self):
#         print(self.__acc_pass)


# acc1=Account("12345","alkama1234")

# print(acc1.__acc_pass)
# print(acc1.acc_no)
# print(acc1.reset_pass())


# class Circle:
#     def __init__(self,radius):
#         self.r =radius

#     def area(self):
#         return (22/7) * self.r**2
    
#     def primetere(self):
#         return 2 * (22/7) * self.r

    
# c1=Circle(21)

# print(c1.area())
# print(c1.primetere())







# class Employee:

#     def __init__(self,role,department,salary):
#         self.role=role
#         self.department=department
#         self.salary=salary

#     def showDetails(self):
#         print("role =",self.role)
#         print("department =",self.department)
#         print("salary =",self.salary)


# e1 = Employee("devloper","bscit",40000)

# e1.showDetails()



# class Engineer(Employee):
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
#         super().__init__("engineer","IT",80000)


# eng1=Engineer("Alkama",21)


# eng1.showDetails()




class Order():

    def __init__(self,item,price):
        self.item=item
        self.price=price

    def __gt__(self,order2):

        return self.price > order2.price

order1=Order("chips",20)
order2=Order("pizza",200)


print(order1<order2)