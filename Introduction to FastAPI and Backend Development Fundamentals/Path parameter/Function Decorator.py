# Custom Function Decorator in FastAPI


from fastapi import FastAPI
from functools import wraps

app = FastAPI


def log_endpoint(func):
   @wraps(func)
   def wrapper(*args,**Kwargs):
      print("hello log end")
      return func(*args,**Kwargs)
   
@app.get("/")
@log_endpoint
def sh():
   return {
      "name": "Robiul Hasan Jisan",
      "age" : "21"
   }





'''
A decorator is a function that modifies or extends the behavior of another function without changing its code.

In Python, functions are first-class objects, so they can be:

passed as arguments

returned from other functions

wrapped by decorators

Functions are objects

def need():
    return "hello python"

x = need()

print (x)

Function inside a function

def need():
    def notneed():
        return "hello python"
    return notneed()
 
x = need()

print (x)


@decorator syntax

def my_decorator(func):
    def wrapper():
        print("Before function")
        func()
        print("After function")
    return wrapper


@my_decorator
def say_hello():
    print("Hello World")

say_hello()

-> What is a decorator?

A function that modifies another function’s behavior without changing its code.

-> Why *args, **kwargs?

To support any function signature.

-> Why use functools.wraps?

To preserve function metadata like name, docstring, and annotations.

-> Where are decorators used in FastAPI?

Authentication, authorization, logging, rate-limiting, dependency injection.

-> Difference between decorator and middleware?

Decorators wrap functions; middleware wraps requests globally.



'''
def need():
    def notneed():
     return "hello python"
    return need()



x = need()

print (x)