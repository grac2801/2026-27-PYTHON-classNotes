# ogracias
# 2026-11-20
# TOPIC: List methods

# imports




# functions




if __name__ == '__main__':
    print('****************')
    print("1. append()")
    print('****************')
    marxes = ['Joe', 'Mary', 'Friday']
    print(marxes)
    marxes.append('Jacob')
    print(marxes)
    
    
    print('****************')
    print("\n\n2. Combine lists using the extend()")
    print('****************')
    others = ['others1', 'others2']
    print(others)
    marxes.extend(others)
    print(marxes)
    
    # reset marxes
    marxes = ['Joe', 'Mary', 'Friday']
    marxes += others
    print(marxes)
    
    
    print('****************')
    print("\n\n3. insert")
    print('****************')
    marxes = ['Joe', 'Mary', 'Friday']
    # insert last name at the start of the marxes list
    marxes.insert(0, "last_name")
    print(marxes)
    
    
    
    print('****************')
    print("\n\n4.delete an item by value using remove()")
    print('****************')
    marxes = ['Joe', 'Mary', 'Friday']
    marxes.remove("Friday")
    print(marxes)
    
    
    print('****************')
    print("\n\n5. remove by using the del and index values")
    print('****************')
    marxes = ['Joe', 'Mary', 'Friday']
    del marxes[-1]
    print(marxes)
    
    
    print('****************')
    print("\n\n6. pop()")
    print('****************')
    marxes = ['Joe', 'Mary', 'Friday']
    marxes.pop(0)
    print(marxes)
    
    names = ['Ezekiel', 'Cody', 'Jose', 'Noah', 'Jacob', 'Peter']
    # Write an algorithm which will find the index for Noah
    searching_for = input('What name are you looking for? ')
    searching_for = searching_for.capitalize()
    found = False
    index = -1
    for i in range(len(names)):
        if names[i] == searching_for:
            found = True
            index = i
            break
        else:
            found = False
    if found == True:
        print('index # =', index) 
    else:
        print('Name not found')       
    
    
    # print('****************')
    print("7. index()")
    print('****************')
    marxes = ['Joe', 'Mary', 'Friday']
    print(marxes.index("Mary", 0, 2))
    
    
    print('\n\n****************')
    print("8. checking if a value is in my list")
    print('****************')
    words = ['a', 'deer', 'Sergios', 'Adrian', 'birds']
    # is the word Adrian in my list
    print('Adrian' in words)
    print('Marvelous' in words)
    
    
    print('\n\n****************')
    print("9. count()")
    print('****************')
    friends = ['Steven', 'Steven', 'Stacy', 'Adeline', 'Jeremy']
    # count how many times Steven is found in my list
    print(friends.count("Steven"))
    
    
    print("-----------------------------Second part-----------------------------")
    print('****************')
    print("10. convert to a string with join() and split()")
    print('****************')
    marxes = ['Joe', 'Mary', 'Frida']
    newString = ', '.join(marxes)
    print(newString)
    
    separator = ' = '
    days = ['Monday', 'Tuesday', 'Wednesday']
    print(type(days))
    joined_days = separator.join(days)
    print(joined_days)
    print(id(joined_days))
    print(type(joined_days))
    
    # use of split
    myBestFriends = 'Joe is my best friend, do you have any friends? '
    myFriendsString = myBestFriends.split(',')
    print(myFriendsString)
    
    
    print('****************')
    print("11. sorting a list sorted | sort")
    print('****************')
    # sorted --> Makes a copy of your list and then sorts it
    # sort --> sorts the current list, It does not make a new list
    marxes = ['Joe', 'Mary', 'Frida', 'Alex', 'Sophia']
    sorted_marxes = sorted(marxes, reverse=True)
    # print(sorted_marxes)
    print('Reversed:', sorted_marxes)
    
    
    # ASCII values
    print(ord('A'))
    print(chr(65))
    
    
    
    marxes = ['Joe', 'Mary', 'Frida', 'Alex', 'Sophia']
    marxes.sort()
    print(marxes)
    
    
    numbers = [7, 3, 8, 2, 0.5, 24, 12]
    numbers.sort(reverse=True)
    print(numbers)
    
    print('****************')
    print("12. length of a list")
    print('****************')
    marxes = ['Joe', 'Mary', 'Frida', 'Alex', 'Sophia']
    print('The length of my list is:', len(marxes))
    
    
    print('****************')
    print("13. Make a copy of a list")
    print('****************')
    # using the = assignment operator
    a = [1, 5, 3]
    print(a)
    print(id(a))
    b = a
    print(b)
    print(id(b))
    
    # Using the copy method
    c = [3, 4, 5]
    print(c)
    print(id(c))
    d = c.copy()
    d[0] = 1000
    print(d)
    print(id(d))
    
    print('****************')
    print("14. 1 shift to the left of items in a list")
    print('****************')
    numList = [1, 2, 3, 4, 5]
    first = numList[0]
    for i in range(1, len(numList)):
        numList[i - 1] = numList[i]
    numList[len(numList) - 1] = first
    print(numList)
    
    print('****************')
    print("Student assignment")
    print('****************')
    nums = [1, 2, 3, 4, 5, 6]
    # double every other items starting with index 1 and print it
    
    for i in range(len(nums)):
        if(i % 2 == 1):
            nums[i] *= 2
    print(nums)
    
    
    print('****************')
    print("15. slices")
    print('****************')
    nums = [1, 2, 3, 4, 5, 6]
    print(nums[0:2])#last number not inclusive
    print(nums[1:5])
    print(nums[:])
    print(nums[-1])
    print(nums[len(nums) - 1])
    # slices and negative values may not always work
    print(nums[-1:-5])
    
    
    
    