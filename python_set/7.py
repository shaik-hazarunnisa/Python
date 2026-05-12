old_hw = {"math", "science", "art"}
new_hw = {"math", "history", "science"}

missing = old_hw - new_hw
additional = new_hw - old_hw

print("Missing:", list(missing)[0])
print("Additional:", list(additional)[0])