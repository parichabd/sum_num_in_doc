FILE_NAME = "Doc/tiger.txt"

persian_digits = "۰۱۲۳۴۵۶۷۸۹"
english_digits = "0123456789"
trans_table = str.maketrans(persian_digits, english_digits)

def extract_numbers(text):
    numbers = []
    num_str = ""

    for ch in text:
        if ch in persian_digits or ch == "٫":
            num_str += ch
        else:
            if num_str:
                numbers.append(num_str)
                #print(num_str)
                num_str = ""
    if num_str:
        numbers.append(num_str)
    return numbers

with open(FILE_NAME, encoding="utf-8") as f:
    text = f.read()

nums = extract_numbers(text)
print(nums)

total = 0
for num_str in nums:
    num_en = num_str.translate(trans_table).replace("٫", ".")
    #print(num_en)
    total += float(num_en)

print("Sum of all numbers =",total)
