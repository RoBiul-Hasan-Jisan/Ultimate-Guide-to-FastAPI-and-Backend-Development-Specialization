from typing import Any


# Custom class as type
class City:
    def __init__(self, name: str, location: int):
        self.name = name
        self.location = location


# Variable pype hints
text: str = "value"
pert: int = 90
temp: float = 37.5

# Two possible types
number: int | float = 12

# Sequence datatype
digits: list[int] = [1, 2, 3, 4, 5]

# Tuple like a list
table_5: tuple[int, ...] = (5, 10, 15, 20, 25)

# Tuple with 2 elements
hampshire = City("hamspshire", 2048593)
city_temp: tuple[City, float] = (hampshire, 20.5)

# Dictionary key and value hinting
shipment: dict[str, Any] = {
    "id": 12701,
    "weight": 1.2,
    "content": "wooden table",
    "status": "in transit",
}


# Hinting function argument and return type
def root(num: int | float, exp: float | None = .5) -> float:
    return pow(num, .5)

'''
1. Why use | instead of Optional[]?
   number: int | float = 12
     In Python 3.10+, int | float is the modern union syntax and is equivalent to Union[int, float].
     It improves readability and removes the need to import typing.Union



2. What does Any mean?
   shipment: dict[str, Any]
      tuple[int, ...] → Immutable sequence of integers of any length

        list[int] → Mutable sequence of integers

        Tuples are safer for read-only structured data. 


3. What does this mean?  city_temp: tuple[City, float]
      A fixed-length tuple:

     index 0 → City

     index 1 → float

  This enforces strict positional structu   

 
4. tuple[int, ...] vs list[int]
     tuple[int, ...] → Immutable sequence of integers of any length

     list[int] → Mutable sequence of integers

     Tuples are safer for read-only structured data.
  
5. Why not use Optional[int] here? pert: int = 90
    
     Because the value is required and can never be None.
     Using Optional[int] would falsely suggest that None is valid.

6. Are type hints enforced at runtime
    
     No. Python ignores them at runtime.They are used by tools like mypy, Pylance, FastAPI, and Pydantic.

7. Why use type hints in APIs

     Generate automatic API docs

     Enable validation (via Pydantic)

     Reduce runtime bugs

     Improve IDE support

8. Bug in this function  
def root(num: int | float, exp: float = 0.5) -> float:
    return pow(num, exp)
       
      exp is ignored.
      def root(num: int | float, exp: float = 0.5) -> float:
      return pow(num, exp)

9. Why use a custom class like City?

    It provides:

     Domain-specific meaning

     Structured data modeling

     Readability and maintainability
     Better than passing raw dictionaries everywhere.
      
10. When should you avoid Any?

     When the structure is known.
     Overusing Any hides bugs and eliminates static guarantees.

11.Can this be used as a request body?

        No
        FastAPI requires Pydantic models for validation.
        FastAPI requires Pydantic models for validation
        from pydantic import BaseModel

          class City(BaseModel):
          name: str
          location: int

12. Optional vs Nullable (API Semantics)
    Concept	                        Meaning
    `str	                             None`
   name: Optional[str] = None	    Field is optional — may be missi


13. Any vs object 

   Type	                   Meaning
   Any	            Type checker disables all checks
   object	        Only methods common to all objects are allowed


Any is a "get out of jail free" card. It tells the type checker: "Trust me, I know what I'm doing; don't check this."

object is the opposite. It says: "This could be anything, so I'm not allowed to do anything to it unless I verify what it is first."

   

Callable: How to type hint a function that is passed as an argument.

Example: func: Callable[[int, int], float] (Takes two ints, returns a float).

Literal: When a value must be one of a specific set of strings or numbers.

Example: status: Literal["pending", "shipped", "delivered"].

Sequence vs Iterable: Use these in function arguments instead of list if you want your function to be flexible (e.g., accepting both lists and tuples).

Annotated: Increasingly important for FastAPI and Pydantic for adding metadata (like validation rules) to types.

  '''
