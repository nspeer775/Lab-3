"""
Camping Trip Part 4
Nia Speer
Remove an item from a list
2/1/26
"""

from Lab3_nspeer_replace import camping_list

# Remove binoculars from the list
camping_list.remove('binoculars')

print(f'\nWe decided not to bring the binoculars.\n\nHere is the final list:')

# Print resulting list
for items in camping_list:
    print(items)

# Print number of items in final list
print(f'\nThere are {len(camping_list)} items in our list.\nHappy camping!')