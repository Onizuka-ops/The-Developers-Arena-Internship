# Student Grade Calculator 🎓

A simple Python-based Student Grade Calculator that accepts a student's name and marks, validates the input, and generates a result with a corresponding grade and performance message.

## Features

- Accepts the student's name and marks as user input.
- Validates marks to ensure they are within the range of 0–100.
- Handles invalid non-numeric inputs using exception handling.
- Assigns grades based on the student's marks.
- Displays personalized feedback based on academic performance.

## Grading System

| Marks Range | Grade |
|:---:|:---:|
| 90–100 | A |
| 80–89.99 | B |
| 70–79.99 | C |
| 60–69.99 | D |
| 0–59.99 | F |

## Technologies Used

- **Language:** Python 3
- **Concepts:** Functions, Conditional Statements, Loops, Type Conversion, Exception Handling, and String Formatting.

## How to Run

1. Clone this repository:

   ```bash
   git clone <repository-url>
   ```

2. Navigate to the project directory:

   ```bash
   cd student-grade-calculator
   ```

3. Run the Python script:

   ```bash
   python main.py
   ```

4. Enter the student's name and marks when prompted.

## Sample Output

```text
Enter Student name: Priya
Enter marks (0-100): 85

📊 RESULT FOR PRIYA:
Marks: 85.0/100
Grade: B
Message: Very Good! Keep it up! 👍
```

## Input Validation

The program ensures that:
- Marks cannot be less than 0 or greater than 100.
- Non-numeric inputs are rejected.
- The user is prompted again until valid marks are entered.

## Project Structure

```text
student-grade-calculator/
│
├── main.py
├── test_cases.txt
└── README.md

**Author:** Lakshya Yadav  
