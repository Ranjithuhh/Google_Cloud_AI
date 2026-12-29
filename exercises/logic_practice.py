"""Five small Python logic exercises with sample solutions."""

# 1. Check whether a number is even or odd.
number = 17
print("1. Even" if number % 2 == 0 else "1. Odd")

# 2. Find the largest of three values.
a, b, c = 12, 27, 19
print("2. Largest:", max(a, b, c))

# 3. Print numbers from 1 to 5.
print("3.", end=" ")
for i in range(1, 6):
    print(i, end=" ")
print()

# 4. Calculate the sum from 1 to n.
n = 5
total = 0
for i in range(1, n + 1):
    total += i
print("4. Sum:", total)

# 5. Count vowels in a word.
word = "artificial"
vowel_count = 0
for ch in word.lower():
    if ch in "aeiou":
        vowel_count += 1
print("5. Vowel count:", vowel_count)
