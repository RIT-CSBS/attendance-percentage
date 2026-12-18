name = input("Enter a name: ")
reg_no = int(input("Enter register number: "))
presentdays = int(input("Enter no of days: "))
total_workingdays = int(input("Enter total days: "))
attendance = (presentdays / total_workingdays) * 100
if attendance >= 90:
    print("Good percentage")
elif attendance >= 70:
    print("Average")
else:
    print("Poor, try to improveprint")
print("\nStudent name:", name)
print("Register number:", reg_no)
print("Attendance percentage:", attendance)

