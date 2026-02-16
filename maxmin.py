def find_max_min(numbers):
    highest = numbers[-1]  # Initialise highest
    lowest = numbers[0]  # Initialise lowest
    output_array = []  # Empty array for our output

    for num in numbers:
        if num > highest:
            highest = num
        if num < lowest:
            lowest = num
    output_array.append(lowest)
    output_array.append(highest)
    return output_array


numbers1 = [2, 4, 1, 0, 2, -1]  # Will print [-1,4]
print(find_max_min(numbers1))

numbers2 = [20, 50, 12, 6, 14, 8]  # Will print [6,50]
print(find_max_min(numbers2))
