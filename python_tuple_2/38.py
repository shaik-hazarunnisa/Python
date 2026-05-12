def contains_value(t, value):
    return any(value in inner for inner in t)

t = (('Red', 'White', 'Blue'), ('Green', 'Pink', 'Purple'), ('Orange', 'Yellow', 'Lime'))
print(contains_value(t, 'White'))
