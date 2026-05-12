orders = ['latte', 'espresso', 'latte', 'tea', 'espresso', 'latte']

menu = {}
for item in orders:
    menu[item] = menu.get(item, 0) + 1

print(menu)
