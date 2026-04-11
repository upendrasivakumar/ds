# creates 3 functions and create every function scoped variables
# in them and create 3 global variables and try to access 
# global variables in every function and try to access every
# function variables in functions and try to access function 
# variables outside of the function

a = 10
b = 20
c = 30
def bcd():
    b_var = "siva"
    print(a, b, c) 
    print(b_var)     

def cef():
    c_var = "sai"
    print(a, b, c)   
    print(c_var)
   
def dhf():
    d_var = "ram"
    print(a, b, c)  
    print(d_var)
  
bcd()
cef()
dhf()
