my_favs = {"Tom", "Jerry", "Ben 10"}
friend_favs = {"Powerpuff", "Jerry", "Scooby"}

common = my_favs.intersection(friend_favs)

if common:
    print("Yes!", list(common)[0], "is common.")