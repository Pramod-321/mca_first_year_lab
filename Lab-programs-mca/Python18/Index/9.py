# Write a python program to demonstrate global and nonlocal keyword using function.  

x = 10

def outer():
    y = 20

    def inner():
        global x
        nonlocal y

        x = 50
        y = 30

    inner()

    print("Nonlocal y =", y)

outer()

print("Global x =", x)