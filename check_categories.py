from categorizer import categorize

tests = [
    ("Salary", 20000),
    ("Swiggy order", -250),
    ("Electricity bill", -1200),
    ("Amazon shopping", -899.50),
    ("Metro card", -60),
    ("Chai at corner stall", -20),
]

for description, amount in tests:
    print(f"{description:25} -> {categorize(description, amount)}")