CATEGORY_KEYWORDS = {
    "Food": ["swiggy", "zomato", "restaurant", "cafe", "dominos",
             "pizza", "grocery", "bigbasket", "blinkit", "zepto"],
    "Travel": ["uber", "ola", "metro", "irctc", "makemytrip",
               "petrol", "fuel", "bus", "flight", "rapido"],
    "Bills": ["electricity", "bill", "recharge", "jio", "airtel",
              "rent", "wifi", "broadband", "water", "gas"],
    "Shopping": ["amazon", "flipkart", "myntra", "ajio", "shopping"],
    "Entertainment": ["netflix", "spotify", "movie", "hotstar",
                      "game", "prime video"],
}


def categorize(description, amount):
    """Return a category name for one transaction."""
    if amount > 0:
        return "Income"

    text = description.lower()
    for category, keywords in CATEGORY_KEYWORDS.items():
        for keyword in keywords:
            if keyword in text:
                return category
    return "Other"