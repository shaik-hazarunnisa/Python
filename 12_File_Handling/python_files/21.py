
def flatten_dict(data, parent_key="", sep="_"):
    flat_dict = {}

    for key, value in data.items():
        new_key = parent_key + sep + key if parent_key else key

        if isinstance(value, dict):
            flat_dict.update(flatten_dict(value, new_key, sep))

       
        elif isinstance(value, list):
            for i, item in enumerate(value):
                if isinstance(item, dict):
                    flat_dict.update(flatten_dict(item, f"{new_key}{sep}{i}", sep))
                else:
                    flat_dict[f"{new_key}{sep}{i}"] = item

        else:
            flat_dict[new_key] = value

    return flat_dict



nested_data = {
    "user": {
        "name": "Alice",
        "address": {
            "city": "Delhi",
            "zip": 110001
        }
    },
    "skills": ["Python", "C"],
    "age": 25
}


result = flatten_dict(nested_data)


print("Flattened Dictionary:")
print(result)