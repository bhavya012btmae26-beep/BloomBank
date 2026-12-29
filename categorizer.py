import re

CATEGORY_KEYWORDS = {
    "Travel": ["uber", "ola", "metro", "irctc", "makemytrip", "petrol",
               "fuel", "diesel", "bus", "flight", "rapido", "rickshaw",
               "fastag","redbus", "toll", "parking", "cab", "taxi", "train",
               "ferry", "shuttle", "hotel", "hostel booking", "cycle rental"],
    "Entertainment": ["netflix", "spotify", "movie", "hotstar", "game",
                      "prime", "youtube", "concert", "bowling", "cricket",
                      "escape room"],
    "Food": ["swiggy", "zomato", "restaurant", "cafe", "dominos", "pizza",
             "grocery", "groceries", "bigbasket", "blinkit", "zepto",
             "tea", "chai", "canteen", "samosa", "latte", "milk", "maggi",
             "burger", "tiffin", "ice cream", "dhaba", "fruit", "vegetable",
             "bakery", "juice", "puri", "momos", "breakfast", "sandwich",
             "kirana", "dosa", "cold drink", "cake", "paratha", "lassi"],
    "Bills": ["electricity", "bill", "recharge", "jio", "airtel", "rent",
              "wifi", "broadband", "water", "gas", "insurance", "premium",
              "maintenance", "tuition", "fees", "fee", "storage", "emi",
              "subscription", "tax"],
    "Shopping": ["amazon", "flipkart", "myntra", "ajio", "shopping", "nike",
                 "zara", "earphones", "notebooks", "kurti", "shoes",
                 "jacket", "skincare", "case", "charger", "stationery",
                 "table", "watch", "backpack", "glasses", "stitching",
                 "sleeve", "saree", "sandals", "screen guard"],
}


def categorize(description, amount):
    """Return a category name for one transaction."""
    if amount > 0:
        return "Income"

    text = description.lower()
    for category, keywords in CATEGORY_KEYWORDS.items():
        for keyword in keywords:
            if re.search(rf"\b{re.escape(keyword)}\b", text):
                return category
    return "Other"