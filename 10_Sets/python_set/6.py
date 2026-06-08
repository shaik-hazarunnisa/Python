a = {"Toy Story", "Frozen", "Moana"}
b = {"Moana", "Coco", "Frozen"}
c = {"Frozen", "Moana", "Up"}

common = a.intersection(b).intersection(c)
print(list(common))