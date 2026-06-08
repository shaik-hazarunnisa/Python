pets = {'Harry': 'owl', 'Ron': 'rat'}
query = 'Hermione'

pet = pets.get(query)

if pet:
    print(f"{query}'s pet is {pet}")
else:
    print("No record, maybe try another student!")