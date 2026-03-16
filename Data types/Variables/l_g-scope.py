def my_function():
    # This variable is local to my_function
    x = 12
    print(x)

my_function()
print(x)  # This will raise an error because x is not defined outside the function

#-- Global variable example--

y = 20 # Global variable

def another_function():
    print(y) # This will access the global variable y   

another_function()
print (y) # This will print 20