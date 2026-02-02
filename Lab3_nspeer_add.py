"""
Camping Trip Part 2
Nia Speer
Add to a list
2/1/26
"""

from Lab3_nspeer_list import camping_list

# Append 5 items to camping list
camping_list.append('cooler')
camping_list.append('ice')
camping_list.append('frizbee')
camping_list.append('clothes')
camping_list.append('lanterns')

# Sort list reversed alphabetically
camping_list.sort()
camping_list.reverse()

# Print modified list
print('\nWe added five more items, here is the new list.\n\nCamping List:')
for item in camping_list:
    print(f'{item}')