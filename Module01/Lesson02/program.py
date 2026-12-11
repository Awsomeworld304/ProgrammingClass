# Lesson 02 - Variables

# A boolean is either True or False.
# Extremely simple primitive type.
my_bool:bool = True

# Integers (or ints) are whole numbers.
my_int:int = 5

# Floats are single-precision 32-bit decimal numbers.
my_float:float = 3.14159

# Doubles are also floats, except they are double-precision 64-bit decimal numbers.
# Doubles are 2x expensive than floats in exchange for double the precision.
# There is not a definite double type in Python.

# Strings are arrays of characters.
# In higher languages like Python and GDScript, they are easy to use.
my_string:str = "Hello, World!"

# This is a function call.
# We are calling the built-in print function.
# Here we are passing our string variable as a paramater, which will print out the resulting string above.
# Try changing the my_string variable's value!
print( my_string )

# Here we are combining types into one string to print it.
# We add our numbers together and convert them into a string format.
print( "Float plus int: " + str( my_int + my_float ) )

# For anyone wondering, if you add an integer and a float together, it will auto-convert to a float automatically.
# This is because the float is 'wider' while the integer is narrower in comparison.
print("Int plus float type: " + str( type( (my_int + my_float) ) ) ) # Prints: float

# However, you can convert it back into an integer, but you lose the precision.
# In this case we lose the decimals, losing data.
print("Int plus float converted back into int type: " + str( type( int(my_int + my_float) ) ) )


# NOTE: Any non-primitive data driven type (e.g. Vector2, Transform)
# will always break down into primitive data types.

# For example: a Vector2 consists of two floats: X and Y.
# Here is a basic Vector2 type.
class Vector2():

    # We store the X and Y coordnates as floats.
    x:float
    y:float

    # This is here so we can define the X and Y coordnates at creation.
    def __init__(self, x:float, y:float) -> None:
        self.x = x
        self.y = y
        pass

    # Formatted to string.
    def __str__(self) -> str:
        return f"({self.x}, {self.y})"
    
    # Helper function to abs each member and return a Vector2.
    def abs(self) -> Vector2:
        return Vector2(abs(self.x), abs(self.y))
    pass

# Now we can create our Vector2 object.
my_vector:Vector2 = Vector2(-5.124, 2.267)

# Now we can print our Vector2 and we see our points.
print("My Vector2: " + str(my_vector) )

# We can always access the x and y members of our Vector2 object.
print("My Vector2 x: " + str(my_vector.x) + " y: " + str(my_vector.y))

print("My Abs Vector2: " + str( my_vector.abs() ) )