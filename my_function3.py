# This function checks the rating and return a category

def check_rating(rating):
    if rating >= 8:
        return "Excelent"
    elif rating >= 5:
        return "Good"
    else:
        return "Average"

# Testing the function
print(check_rating(9.0))
print(check_rating(6.5))
print(check_rating(3.5))