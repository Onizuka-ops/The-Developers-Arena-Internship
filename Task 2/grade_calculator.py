
name = input("Enter Student name: ")

def validate(marks: float) -> bool:
    if marks < 0 or marks > 100:
        return False
    return True

while True:
    try:
        marks = float(input("Enter marks (0-100): "))

        if validate(marks):
            break
        else:
            print("Please enter marks in the range 0-100")

    except ValueError:
        print("Please enter a valid number!")

if marks >= 90:
    grade = "A"
    message = "Excellent Work! You are among the top students of the class."

elif marks >= 80:
    grade = "B"
    message = "Very Good! Keep it up! 👍"

elif marks >= 70:
    grade = "C"
    message = "You passed! Good, but you can do better."

elif marks >= 60:
    grade = "D"
    message = "You passed! You are barely above passing marks. Study more next time."

else:
    grade = "F"
    message = "Failed. Better luck next time!"

print(f"\n📊 RESULT FOR {name.upper()}:")
print(f"Marks: {marks}/100")
print(f"Grade: {grade}")
print(f"Message: {message}")
