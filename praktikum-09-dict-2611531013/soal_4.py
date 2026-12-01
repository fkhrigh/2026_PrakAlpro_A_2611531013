class_students = input().split()
submitted = input().split()

submitted_set = set(submitted)

print("Submitted:", len(submitted_set), "students")

not_submitted = set(class_students) - submitted_set
print("Not submitted:", len(not_submitted), "students")

for student in class_students:
    if student not in submitted_set:
        print(student)