def find_largest(numbers):
    if not numbers:
        return None

    largest = numbers[0]
    for num in numbers:
        if num > largest:
            largest = num
    return largest

numbers = [12 , 3 , 7 , 5 , 43 , 38]

print(find_largest(numbers))