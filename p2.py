def calculate_total(m1, m2, m3):
    return m1 + m2 + m3

def calculate_average(total):
    return total / 3

def calculate_grade(avg):
    if avg >= 90:
        return "A"
    elif avg >= 75:
        return "B"
    elif avg >= 60:
        return "C"
    elif avg >= 50:
        return "D"
    else:
        return "F"

print("📚 Student Grade Calculator")

name = input("Enter student name: ")
m1 = float(input("Enter marks for Subject 1: "))
m2 = float(input("Enter marks for Subject 2: "))
m3 = float(input("Enter marks for Subject 3: "))

total = calculate_total(m1, m2, m3)
avg = calculate_average(total)
grade = calculate_grade(avg)

print("\n====== RESULT ======")
print(f"Student Name : {name}")
print(f"Total Marks  : {total}")
print(f"Average      : {avg:.2f}")
print(f"Grade        : {grade}")
print("====================")
