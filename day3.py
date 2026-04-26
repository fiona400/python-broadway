print(True and True)
print(2 == 2 and 1 >= 1)
print("hello" != "test" and True)
logged_in = False
print(not (logged_in))
""
if 2 == 2:
    print("this is true")
    print("this is also true block")
else:
    print("this is else")
logged_in = False


per = 100
if per < 0 or per > -4:
    print("invalid number")
else:
    print("valid number")

gpa = 3.6
if gpa <= 3.6 or gpa == 4.0:
    print("A+")
else:
    print("A")

gpa = 3.65
if gpa <= 3.6 or gpa == 4.0:
    print("A+")
elif gpa <= 3.4 or gpa >= 3.59:
    print("A")
    if gpa == 3.45:
        print("pass")
    elif gpa == 3.59:
        print("A")
elif gpa <= 3.0 or gpa >= 3.39:
    print("B+")
elif gpa <= 1.0 and gpa >= 2.5:
    print("D")
else:
    print("NG")

gender = "M"
if gender == "M":
    print("Male")
else:
    print("Female")

data = "male" if gender == "M" else "Female"
print(data)
