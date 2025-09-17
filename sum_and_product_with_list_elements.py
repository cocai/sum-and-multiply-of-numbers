# Kérjük be a számokat
numbers = input("Give numbers (seperated with spaces): ")

# A számokat egy listába rendezzük (split() segítségével)
num_list = [int(y) for y in numbers.split()]

# Az összeg kiszámítása
sum = sum(num_list)

product = 1
for num in num_list:
    product *= num

# Kiírjuk az eredményeket
print(f"Sum: {sum}")
print(f"Multiply of numbers: {product}")
