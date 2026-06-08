import json

try:
    with open("config.json", "r") as file:
        config = json.load(file)

    # Update values
    config["version"] = "2.0"
    config["feature_enabled"] = True

    with open("config.json", "w") as file:
        json.dump(config, file, indent=4)

    print("Configuration updated successfully")

except FileNotFoundError:
    print("JSON file not found")