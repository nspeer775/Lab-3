"""
Camping Trip Part 3
Nia Speer
Replace an item in a list
2/1/26
"""

from Lab3_nspeer_add import camping_list

# Replace 7th item from the list
camping_list[6] = 'binoculars'

print(f'\nLet\'s bring binoculars instead of the frizbee!\n')
print(f'The first 6 items of the new list are:')

# Print items that come before binoculars
for items in camping_list[0:6]:
    print(items)

# Print binoculars in slice notation
print(f'\nThe 7th item is the {camping_list[6]}.')

# Print the items after binoculars
print(f'\nThe last 8 items are:')
for items in camping_list[7:]:
    print(items)