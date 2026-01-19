
# Algorithm for Programming Assignment 3

# Keep the original program (solution to Exercise P8.17 ) up to the creation of the incomes dictionary with the key (country name) and values (per capita income).

#     • Create a new dictionary (letters) with the key (alphabet letter) and values (a set of the country names that start with the letter in the key). Follow the steps below to create this dictionary:

#         o iterate over the keys (country names) in the first dictionary (incomes)
#             § if the first letter of the key (country name) is not a key in the new dictionary (letters)
#                 • add a new entry to the dictionary: key: first letter of the country name, value: an empty set

#             § add the country name to the set, indexed by the first letter of the country name as the key
    
#     • Modify the part for reading queries from the user and responding in the original program. Follow the steps below for the user input and the program response:

#         o Prompt the user for input

#         o if the text entered by the user is of length == 1:
#             § use the new dictionary (letters) to list the countries starting with that letter
        
#         o else use the text entered by the user to look for the country name in the first dictionary (incomes) and
        
#         o if found print the per capita income
        
#         o else print the text entered is not a recognized country


##
# Read a database of per capita income by country and allow the user to
# query it.
#
# Load the data into a dictionary.
incomes = {}
inf = open("rawdata_2004.txt", "r")

for line in inf:
    parts = line.split("\t")

    # Remove the dollar sign and comma.
    parts[2] = parts[2].replace("$", "")
    parts[2] = parts[2].replace(",", "")

    # Add the country to the dictionary.
    incomes[parts[1].upper()] = float(parts[2])

letters = {}
for country in incomes.keys() :
    firstLetter = country[0]
    if firstLetter not in letters :
        letters[firstLetter] = set()
    letters[firstLetter].add(country)

# Read queries from the user and respond to them.
country = input("Enter a country name (or type quit to quit): ").upper()

while country != "QUIT" :
    
    if len(country) == 1 :
        if country in letters :
            print("Were you looking for one of these countries?")
            for name in sorted(letters[country]) :
                print(name)
        else :
            print("That wasn't a recognized country.")
    elif country in incomes :
        print(f"The per capita income is ${incomes[country]:,.2f}")
    else :
        print("That wasn't a recognized country.")  
    print()

    # Read the next country from the user.
    country = input("Enter a country name (or type quit to quit): ").upper()


