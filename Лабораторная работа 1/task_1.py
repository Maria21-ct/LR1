numbers = [2, -93, -2, 8, None, -44, -1, -85, -14, 90, -22, -90, -100, -8, 38, -92, -45, 67, 53, 25]

new_numbers = numbers[0:4] + numbers[5:]
count_nembers = len(numbers)
total_numbers = sum(new_numbers)
none_nember = total_numbers / count_nembers
numbers[4] = none_nember


# TODO заменить значение пропущенного элемента средним арифметическим

print("Измененный список:", numbers)
