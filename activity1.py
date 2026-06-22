# 1) Ask the student if they had a medical cause and store the answer in `medical_cause`.
medical_cause= input("DID YOU HAVE A MEDICAL CAUSE ? (Y/N): ").strip().upper()
# (Also clean the input so it becomes either 'Y' or 'N'.)

# 2) If `medical_cause` is 'Y':
if medical_cause=="Y":
# - Print that the student is allowed to attend the exam.
    print("YOU ARE ALLOWED TO ATTEND THE EXAM. ")
# 3) Otherwise (medical_cause is 'N'):
else:
# a) Ask for the student’s attendance percentage and store it in `atten`.
    atten=int(input("ENTER YOUR ATTENDANC: "))
# b) If `atten` is 75 or more:
    if atten>=75:
# - Print "Allowed"
        print("YOU ARE ALLOWED TO ATTEND THE EXAM.")
# c) Else:
    else:
# - Print "Not allowed"
        print("YOU ARE NOT ALLOWED TO ATTEND THE EXAM.")