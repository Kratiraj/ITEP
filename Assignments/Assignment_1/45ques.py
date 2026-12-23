# Find the sum of 28 terms of an Arithmetic Progression -21 -18 -15 -12 . . . . .

first_number = -21
second_number = -18
difference = second_number - first_number
term_find = 28

last_term = first_number + (term_find - 1)*difference
sum_of_28_number = term_find*(first_number + last_term)/2
print(sum_of_28_number)