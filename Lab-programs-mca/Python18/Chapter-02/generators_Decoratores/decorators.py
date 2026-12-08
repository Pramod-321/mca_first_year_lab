# 1. The Decorator (takes the original function as input)
def my_decorator(original_func):
    
    # 2. The Wrapper (adds the extra steps)
    def wrapper():
        print("--- Before function runs ---")
        original_func()  # Runs your actual function
        print("--- After function runs ---")
        
    # 3. Return the upgraded function
    return wrapper
@my_decorator
def say_hello():
    print("Hello, Student!")

# # Call your function normally
# say_hello()
