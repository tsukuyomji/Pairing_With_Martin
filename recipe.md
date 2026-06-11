# Check Todo Function Design Recipe

## 1. Describe the Problem

As a user
So that I can find my tasks among all my notes
I want to check if a line from my notes includes the string `#TODO`.

## 2. Design the Function Signature

```python

def includes_todo(note):
    # Parameters:
    #.   String: the user's note
    #
    # Side-effects:
    #.   Nothing
    #
    # Returns:
    #.   
    #.  Boolean: True/False based on whether string contains #TODO
    pass

```

## 3. Create Examples as Tests

_Make a list of examples of what the function will take and return._

```python

"""
Given an empty string
It raises an exception
"""
includes_todo("") #=> Raises exception

"""
Given an invalid date type that is not a string
It raises an exception
"""
includes_todo(10) #=> Raises exception
includes_todo(10.2) #=> Raises exception


"""
Given a string of string characters, not containing #TODO
It returns False
"""
includes_todo("ashr8gfh8wqrthw8fhosajdfasdfgaujsdfha823r324") #=> False


"""
Given a short string with the #TODO tag
It returns True
"""
includes_todo("#TODO") #=> True

"""
Given a sentence with the #TODO tag
It returns True
"""
includes_todo("This is an #TODO example of a todo") #=> True

"""
Given a string with the word #todo
It return False
"""
includes_todo("This is #todo not is #EHFEUIE valid todo") #=> False

```