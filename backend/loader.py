import json

def load_data(path):
    with open(path, "r") as f:
        return json.load(f)

def load_all_data():
    return {
        "DSA": load_data("data/dsa.json"),
        "Behavioral": load_data("data/behavioral.json"),
        "System Design": load_data("data/system_design.json"),
        "ML": load_data("data/ml.json"),
        "SQL": load_data("data/sql.json"),
        "Statistics": load_data("data/stats.json"),
        "Product": load_data("data/product.json"),
        "Case Study": load_data("data/case_study.json")
    }