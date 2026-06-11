from lib.includes_todo import *
import pytest

"""
Given an empty string
It raises an exception
"""
def test_raises_exception_if_empty_string():
    with pytest.raises(Exception) as e:
        includes_todo("") #=> Raises exception
    assert str(e.value) == "Empty strings are not valid"

"""
Given an invalid date type that is not a string
It raises an exception
"""
def test_raise_exception_if_not_called_with_string_but_integer():
    with pytest.raises(Exception) as e:
        includes_todo(10) #=> Raises exception
    assert str(e.value) == "Note must be string"
    
def test_raise_exception_if_not_called_with_string_but_float():
    with pytest.raises(Exception) as e:
        includes_todo(10.2) #=> Raises exception
    assert str(e.value) == "Note must be string"



"""
Given a string of string characters, not containing #TODO
It returns False
"""
def test_note_with_no_valid_todo():
    result = includes_todo("ashr8gfh8wqrthw8fhosajdfasdfgaujsdfha823r324") 
    assert result == False


"""
Given a short string with the #TODO tag
It returns True
"""
def test_todo_in_note():
    result = includes_todo("#TODO") 
    assert result == True


"""
Given a string with the word #todo
It return False
"""
def test_todo_note_in_note():
    result = includes_todo("This is #todo not is #EHFEUIE valid todo")
    assert result == False

"""
Given a sentence with the #TODO tag
It returns True
"""
def test_todo_in_middle_of_string():
    result = includes_todo("This is an #TODO example of a todo") 
    assert result == True