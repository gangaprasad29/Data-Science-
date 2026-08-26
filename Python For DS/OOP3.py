## Inheritance & Ploymorphism

## Class Relationships
"""
  Aggregation:(Has-A relationship)
      - means one class owns(owner of) the other class
      -Aggregation is a relationship between two classes where one object uses/contains another object, but both objects can exist independently.
      -Aggregation = "has-a" relationship, but the contained object can exist independently.
"""

## Inheritance
"""
 -Inheritance is a concept where one class inherits the properties and methods of another class.
 -Inheritance allows a child class to reuse the attributes and methods of a parent class.



 - if child dont have a construcor then it runs the parent's constructor

 -if child has its own constructor then it wont execute parent constructor

 - child can't access private members of the parent class
"""

# method overriding

# super keyword(used to access parent's methods)  ----- imp keywords in oops->(self,static,super)
# super cant access attributes it can access methods of parent and it is used inside the child class


"""
  Types of Inheritance:
    Single Inheritance
    Multilevel Inheritance
    Hierarchical Inheritance
    Multiple Inheritance(Diamond Problem)
    Hybrid Inheritance
"""

## Polymorphism
"""
  - means having multiple faces
  -In OOP, it means the same method/function name can behave differently depending on the object that is using it.

  -Method Overriding:Method overriding happens when a child class provides its own implementation of a method that already exists in the parent class.

  -Method Overloading(python dont have method overloading):Method overloading means having the same method name with different parameters inside same class

  -Operator Overloading(same operator behaves differnet in different situations ):Operator overloading means giving an operator such as +, -, >, or == a specific behavior for objects of your class.

"""



## Abstraction (hidden)
"""
- Abstraction means hiding unnecessary implementation details and showing only the essential functionality to the user.

"""