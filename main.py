# 1-m
numbers = [10, 20, 30, 40, 50]
print(f"numberlar = {numbers}")

if 30 in numbers:
    print("Bor")
else:
    print("Yoq")


new_roy = numbers[-2:]
print(f"yangi royhat - {new_roy}")


# 2-m
fruits = ["apple", "banana", "cherry"]
print(fruits)

fruits.append("kiwi")
print(f"kiwi oxiriga qo'shildi: {fruits}")

fruits.remove("banana")
print(f"banana ochirilib tashlandi: {fruits}")

print(f"cherryni indexi: {fruits.index('cherry')} ")

fruits.insert(1, "peach")
print(f"peach qo'shildi: {fruits}")

fruits.sort()
print(f"tartiblangan: {fruits}")

# 3-m
scores = [85, 90, 78, 92, 88]
print(scores)

summa = sum(scores)
print(f"summasi: {summa}")

new_roy = scores
print(f"yangi royhat: {new_roy[::-1]}")


# 4-m
itmes = [1, 2, 2, 3, 3, 4, 1]
print(itmes)

itmes.sort()
print(f"tartiblangan: {itmes}")

print(f"birinchi va oxirgi: {itmes[0], itmes[-1]}")

print(f"uzunlik: {len(itmes)}")


# 6-m
values = [12, 5, 8, 19, 3, 15]
print(values)

print(f"eng kattasi: {max(values)}")

print(f"eng kichigi: {min(values)}")

farqi = max(values) - min(values)
print(f"farqi: {farqi}")

m = values.index(max(values))
print(f"eng kattani indexi: {m}")

m = values.index(min(values))
print(f"eng kichigini indexi: {m}")

print(values)


# 7-m
words = ["apple", "banana", "cherry", "date"]
print(words)

words.reverse()
print(f"teskari: {words}")

new_roy = words
print(f"yangi royhat: {new_roy}")

new_roy.sort()
print(f"tartiblangan: {new_roy}")


# 8-m
data = [10, 20, 30, 40, 50]
print(data)

if 30 in data:
    print("bor")
else:
    print("yoq")


if 30 in data:
    i = data.index(30)
    print(f"30 ning index: {i}")
else:
    print("yoq")

data[i] = 35
print(i)

data.append(60)
print(f"60 qo'shildi: {data}")

print(data)


# 9-m
nums = [1, 2, 3, 4, 5, 6, 7, 8, 9]
print(nums)


juft = sorted(n for n in nums if n % 2 == 0 )
print(juft)

summa = sum(juft)
print(f"juftlarni yig'indisi: {summa}")

juft.sort()
print(f"osish tartibida: {juft}")

juft.append(10)
print(f"10 qo'sildi: {juft}")

print(juft)
