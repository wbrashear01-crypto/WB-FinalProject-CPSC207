# Problem 1
# making for_for_all function
def for_for_all(some_list):
    result=True
    for val in some_list:
        if val>=6:
            result=False
    return result

# these are tests I'm conducting on my code
print(for_for_all([1,5,3,4]))
# We know this would be true when you run the code
# now conducting our second test
print(for_for_all([5,3,7,5]))
# we know this would return/print False since 7 is not less than 6

# now to test my own examples
print(for_for_all([7]))
# the above code would print False
print(for_for_all([9,9,9]))
# the above code would print True
print(for_for_all([]))
# we know the above code would print True when ran

# Now to create the for_for_some function
def for_for_some(some_list):
    result=False
    for val in some_list:
        if val<6:
            result=True
    return result

# now to try the given tests
print(for_for_some([7,8,7,9]))
# we know the above code would print False, we know 6 isn't less than 6
print(for_for_some([1]))
# when ran, the above function would print True
print(for_for_some([]))
# the above code would print False since the list is empty

