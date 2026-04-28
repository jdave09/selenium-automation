import json

def get_config(env):
    with open("config/config.json") as f:
        data = json.load(f)

    return data[env]