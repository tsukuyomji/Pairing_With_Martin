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
    if note == "":
        raise Exception("Empty strings are not valid")
    if type(note) != str:
        raise Exception("Note must be string")

    return "#TODO" in note
    