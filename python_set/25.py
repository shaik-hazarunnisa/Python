from itertools import combinations

kids = {"Amy", "Bob", "Cara", "Dan", "Eva"}
teams = combinations(kids, 3)

for team in teams:
    print(team)