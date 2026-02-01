"""
Camping Trip Part 1
Nia Speer
Create and sort a list
2/1/26
"""

# Create camping list
camping_list = ['tent', 'blankets', 'bug spray', 'water bottles', 'lighter', 'firewood', 'sleeping bag', 'fishing poles', 'cooking prongs', 'fish bait']

# Print the number of items in list
print(f'There are {len(camping_list)} items in our camping list.\n')

# Sort the list alphabetically
camping_list.sort()

# Print sorted camping list
print(f'Camping List:')
for item in camping_list:
    print(item)