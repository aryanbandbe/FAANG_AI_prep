from backend.loader import load_all_data
from backend.engine import get_question

data = load_all_data()

q = get_question(data, "DSA", "Beginner")

print(q)