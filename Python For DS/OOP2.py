## Encapsulation

"""
  Q}  Write OOP classes to handle the following scenarios:
A user can create and view 2D coordinates
A user can find out the distance between 2 coordinates
A user can find the distance of a coordinate from origin
A user can check if a point lies on a given line
A user can find the distance between a given 2D point and a given line
"""

class Point:

  def __init__(self,x,y):
    self.x_cod=x
    self.y_cod=y

  def __str__(self):  # this magic method used to print
    return '<{},{}>'.format(self.x_cod,self.y_cod)

  def euclidean_distance(self,other):
    return ((self.x_cod - other.x_cod)**2 + (self.y_cod - other.y_cod)**2)**0.5

  def origin_distance(self):
    return ((self.x_cod)**2 + (self.y_cod)**2)**0.5



class Line:
    def __init__(self, A, B, C):
        self.A = A
        self.B = B
        self.C = C

    def __str__(self):
        return '{}x + {}y + {} = 0'.format(self.A, self.B, self.C)
    
# A user can check if a point lies on a given line
    def point_on_line(line,point):
       if line.A*point.x_cod + line.B*point.y_cod + line.C == 0:
          return "lies on the line"
       else:
          return "does not lie on the line"

# A user can find the distance between a given 2D point and a given line(formula = |Ax+By+C|/(A^2+B^2)^1/2)
    def distance_from_point(line,point):
      return abs((line.A*point.x_cod+line.B*point.y_cod+line.C)/(line.A**2 + line.B**2)**0.5)


# Creating points
p1 = Point(4, 6)
p2 = Point(7, 1)

print(p1)
print(p2)

# Distance between two points
print(p1.euclidean_distance(p2))

# Distance from origin
print(p2.origin_distance())


# Creating a line
l1 = Line(2, 3, 6)

print(l1)

# Check if point lies on line
print(l1.point_on_line(p1))

# Distance between point and line
print(l1.distance_from_point(p1))


########## Refrence Variable

## instance variable 
"""
   value of instance bariable is different for differemt object
   ex.  self.name is different of obj1 and boj2
"""

#### Encapsulation
"""
-In Python, encapsulation means bundling data and methods together inside a class and restricting direct access to some data.

- using encapsulatinon we make attributes private (encapsulation=data+ 2 Methods)

-When we use __ before an instance variable, Python applies name mangling to that variable.
Therefore, __balance is not truly private. Python simply makes accidental/direct access harder by changing its name.

  -here in this we use '__' before variable to make it private and in python notheing is truely private when we do (__blaance=self.balance) then it create _className__balance named variable so other cant change it 


  -------- Getter and Setter are methods used to access and modify encapsulated (private) variables in a controlled way.
  ex. these getter and setter are given to the juniour developeres to access and change the variable value while keeping varible private
  OR
  In a real project, getters and setters can provide a controlled interface for other developers (including junior developers) to access or modify internal data without exposing the implementation directly.
"""

## Collection of objects


## Static Variables(Vs Instance variables)
"""
instance variable ka value hr object ke liye alag hota hain (instance variable object ka hota hai)
aur static variable ka value hr obhect ke liye same hota hain(static variable class ka hota hai)

ex. customer name and balance should be instance variable and bank's IFSC code should be static variable
"""