def count_frequencies(numbers):
    frequencies = {}
    for num in numbers:
        if num in frequencies:
            frequencies[num] += 1
        else:
            frequencies[num] = 1

    return frequencies

numbers = [2,5,2,7,2, 3, 4, 4 , 3]

print(count_frequencies(numbers))