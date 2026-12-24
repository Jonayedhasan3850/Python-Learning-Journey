# String Case Conversion

name = "jonayed"

# Converts all characters into uppercase
print(f'{name.upper()}')

# Converts all characters into lowercase
print(f'{name.lower()}')

Name = "This is AHK Group"

# Converts the first letter of each word into uppercase
print(f'{Name.title()}')


# Cleaning Text

box = "                 gold"

# Removes leading and trailing whitespace
print(f'{box.strip()}')


# String Searching (Finding the index of a character or substring)

# find() returns the index of the first occurrence
print('Dhaka'.find('ka'))  # Output: 3

# Returns -1 if the substring is not found
print('DHAKA'.find('xy'))  # Output: -1

# index() returns the index of the first occurrence
print('DHAKA'.index('KA'))  # Output: 3

# count() counts how many times the substring appears
print('DHAKA'.count('KA'))  # Output: 1