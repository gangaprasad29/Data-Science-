#### everythin in python is a object like list,string,etc
"""
-- using oop user/someone can create their own datatype ex. magic methods

  all data types in python like integer,float,list,set,etc are classes in python and 
  when we creare a variable of this datatype then the veriable is called python object of that class 
"""

## oop solves/helps generality to specificity(oop gives a power to user to create their own data types)

"""
  # Class: class is a blueprint of creating a object (it tells how its the object inside it shoud beheve)
          
"""


"""
  Object: object is an instance of a class

  syntax:
    objectname=classname()


    -- constructor is a special function inside the class - because it has superpower(to execute the code inside it we dont need to call it explicitely it runs outomaticelly when we create a object)

    a thing/operation for which we dont want to give the customer/user that code we write in constructor
    Ex. if god is a programmer , earth is a class and human is a object then deth is a constructor(because control of deth is what human dont have)

    ---(imp)  constructor is used to write configuration related code

"""


## creating a class

# class Atm:
#   #constuctor
#   def __init__(self):
#     self.pin=''
#     self.balance=0
# #creating object
# obj=Atm()
# print(type(obj))


## Methods vs Functions
"""
  a funciton inside a class is called as method , and a function outside a class is called function
"""

# L = [1,2,3]
# len(L) # function ->bcos it is outside the list class
# L.append()# method -> bcos it is inside the list class


##(imp) Magic Methods 
"""
  In Python, magic methods (also called dunder methods, short for "double underscore") are special methods with names surrounded by double underscores, such as __init__, __str__, and __len__. They allow you to define how objects of your class behave with built-in operations.

  
"""



## Self
"""
- self is the current object.
  -self is a reference to the current object of a class.
It is used to access the attributes and methods of the current object.
Python automatically passes the current object as self when calling an instance method.
It helps each object maintain its own data.

-- oops goldan rule says that in class one function can not talk other function inside class
to do that you need a object of that class inside the class so that the communication should happen

-- inshort self is used to establish interclass communication
"""


#### creatig lelf dataType for performing fraction operations and showing results in fractoin


class Fraction:
    #parameterized constructor
    def __init__(self, x, y):
        self.nr = x
        self.dr = y

    def __str__(self):
        return '{}/{}'.format(self.nr, self.dr)

    def __add__(self, other):
        new_nr = self.nr * other.dr + self.dr * other.nr
        new_dr = self.dr * other.dr
        return '{}/{}'.format(new_nr, new_dr)

    def __sub__(self, other):
            new_nr = self.nr * other.dr - self.dr * other.nr
            new_dr = self.dr * other.dr
            return '{}/{}'.format(new_nr, new_dr)


fr1 = Fraction(3, 4)
fr2 = Fraction(1, 2)

print(fr1)
print(fr2)

print(fr1 + fr2)
print(fr1 - fr2)