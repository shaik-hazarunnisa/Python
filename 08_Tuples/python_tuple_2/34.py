def sort_by_float_desc(t):
    return sorted(t, key=lambda x: float(x[1]), reverse=True)

def main():
    t = (('item1', '12.20'), ('item2', '15.10'), ('item3', '24.5'))
    result = sort_by_float_desc(t)
    print(result)

if __name__ == "_main":
    main()