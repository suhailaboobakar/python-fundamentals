def count_frequencies(numbers):
    dict = {}
    for num in numbers:
        if num in dict:
            dict[num] += 1
        else:
            dict[num] = 1

    return dict

numbers = [2,5,2,7,2]

print(count_frequencies(numbers))