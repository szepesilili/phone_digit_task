from insertion_sort import insertion_sort


def letter_combinations(digits):

    if len(digits) > 4:
        raise ValueError("Maximum 4 digits allowed.")

    for digit in digits:
        if digit not in "23456789":
            raise ValueError("Digits must be between 2 and 9.")

    phone_map = {
        "2": "abc",
        "3": "def",
        "4": "ghi",
        "5": "jkl",
        "6": "mno",
        "7": "pqrs",
        "8": "tuv",
        "9": "wxyz"
    }

    if not digits:
        return []

    result = [""]

    for digit in digits:
        letters = phone_map[digit]
        new_result = []

        for combination in result:

            for letter in letters:
                new_result.append(combination + letter)

        result = new_result

    #return sorted(result)
    return insertion_sort(result)

if __name__ == "__main__":

    try:
        user_input = input("Please enter 1 to 4 digits using numbers from 2 to 9: ")
        combinations = letter_combinations(user_input)

        print(combinations)

    except ValueError as error:

        print(error)