course1 = float(input("enter your score for course 1: "))
course2 = float(input("enter your score for course 2: "))
course3 = float(input("enter your score for course 3: "))
average = (course1 + course2 + course3)/3

if course1 > 80:
    print("A for course 1")
elif course1 > 70:
    print("B for course 1")
elif course1 > 60:
    print("C for course 1")
elif course1 >50:
    print("D for course 1")
else:
    print("Failed course 1")

if course1 > 50:
    print("You have passed course 1!")

if course2 > 80:
    print("A for course 2")
elif course2 > 70:
    print("B for course 2")
elif course2 > 60:
    print("C for course 2")
elif course2 >50:
    print("D course 2")
else:
    print("Failed course 2")

if course2 > 50:
    print("You have passed course 2!")

if course3 > 80:
    print("A for course 3")
elif course3 > 70:
    print("B for course 3")
elif course3 > 60:
    print("C for course 3")
elif course3 >50:
    print("D course 3")
else:
    print("Failed course 3")

if course3 > 50:
    print("You have passed course 3!")

if average > 80:
    print("overall grade : A")
elif average > 70:
    print("overall grade : B")
elif average > 60:
    print("overall grade : C")
elif average > 50:
    print("overall grade : D")
else:
    print("you have failed school in its entirety")

if average > 50:
    print("you have passed this semester")
                   
                         
