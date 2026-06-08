#What happens if you try to use a list as a dictionary key? Why?
my_dict = {}
my_list = [1, 2, 3]

my_dict[my_list] = "value"   