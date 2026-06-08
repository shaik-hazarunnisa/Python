def group_by_module(logs):
    module_count = {}

    for log in logs:
        module = log["module"]

        if module in module_count:
            module_count[module] += 1
        else:
            module_count[module] = 1

    return module_count
logs = parse_logs("logfile.txt")
result = group_by_module(logs)

print("Logs grouped by module:")
for module, count in result.items():
    print(module, ":", count)