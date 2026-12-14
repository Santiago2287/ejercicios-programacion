numbers = [2, 1, 1, 2]

def first_repeat(numbers):
    only_one_list = []
    for number in numbers:
        if number in only_one_list:
            return number
        only_one_list.append(number)
    return None

print(first_repeat(numbers))
