
square=lambda a:a*a
rectangle=lambda l,b:l*b
triangle=lambda b,h:0.5*b*h

a=float(input("Enter side of the square : "))
print("Area of square : ",square(a))

l=float(input("Enter the length of rectangle : "))
b=float(input("Enter the breadth of rectangle : "))
print("Area of reactangle : ",rectangle(l,b))

base=float(input("Enter the base of triangle : "))
h=float(input("Enter the height of triangle : "))
print("Area of triangle : ",triangle(base,h))

