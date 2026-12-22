#and or not

#and 
#in this case , all conditions must be true for the final result to be true.
age = 20
has_ticet = False
if age >=18 and has_ticet == False :
    print("you can enter")
else :
    print("you cannot enter")

#or
#in this case , it is sufficient for at least one of the conditions to be true for final result to be true
has_card = False
has_passport =  True
if has_card or has_passport :
    print("Identity confirmed")
else :
    print("Identity  not confirmed")
#not
#not meanse it reverses the result of a condition
is_locked = True
if not is_locked :
    print("door is open")
else:
    print("door is locked")