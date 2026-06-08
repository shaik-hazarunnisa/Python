codes = {'alpha': 'ok', 'beta': 'wait'}
new_labels = {'alpha': 'red', 'beta': 'blue'}

updated = {new_labels[k]: v for k, v in codes.items()}

print(updated)
