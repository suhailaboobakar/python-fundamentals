def count_occurences(numbers , target):
    target = target
    count = 0
    for num in numbers:
        if num == target:
            count+=1
    return count


numbers = [2,5,2,7,2]
print(count_occurences(numbers , 2))