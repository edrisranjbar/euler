def number_to_words(n):
    ones = ["", "one", "two", "three", "four", "five", "six", "seven", "eight", "nine"]
    tens = ["", "", "twenty", "thirty", "forty", "fifty", "sixty", "seventy", "eighty", "ninety"]
    teens = ["ten", "eleven", "twelve", "thirteen", "fourteen", "fifteen", "sixteen", "seventeen", "eighteen", "nineteen"]

    if n == 1000:
        return "onethousand"
    
    words = ""

    # handle hundreds
    hundreds_digit = n // 100
    if hundreds_digit > 0:
        words += ones[hundreds_digit] + "hundred"
        if n % 100 != 0:
            words += "and"

    reminder = n % 100

    # Handle reminder (1 - 99)
    if reminder > 0 :
        if reminder < 10:
            words += ones[reminder]
        elif reminder < 20:
            words += teens[reminder - 10]
        else:
            tens_digit = reminder // 10
            ones_digit = reminder % 10
            words += tens[tens_digit] + ones[ones_digit]
    return words


def count_letters():
    total = 0
    for i in range(1, 1001):
        total += len(number_to_words(i))
    print(total)

count_letters()


# print(number_to_words(1000))
# print(number_to_words(950))
# print(number_to_words(441))
# print(number_to_words(91))
# print(number_to_words(4))