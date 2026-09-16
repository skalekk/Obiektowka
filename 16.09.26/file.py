nums = []
for x in range(1,11):
    nums.append(int(input(("podaj liczbę"))))
min = -99999999
max = 99999999
for x in nums:
    if x < min:
        min = x
    elif x > max:
        max = x
print(f"min: {min}, max: {max}")