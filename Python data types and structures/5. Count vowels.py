s = input().lower()
count = 0

vowels = 'aeiou'

for chr in s:
    if chr in vowels:
        count += 1
print(f"Number of vowels: {count}")