#yoo making a neew project
def calculate_cgpa():
    # Define standard letter grade to grade point mapping
    grade_mapping = {
        'A+': 4.0, 'A': 4.0, 'A-': 3.7,
        'B+': 3.3, 'B': 3.0, 'B-': 2.7,
        'C+': 2.3, 'C': 2.0, 'C-': 1.7,
        'D+': 1.3, 'D': 1.0, 'F': 0.0
    }
    
    print("--- Cumulative Grade Point Average (CGPA) Calculator ---")
    
    try:
        num_courses = int(input("Enter the total number of courses: "))
        if num_courses <= 0:
            print("Number of courses must be greater than 0.")
            return
    except ValueError:
        print("Please enter a valid integer.")
        return

    total_quality_points = 0.0
    total_credits = 0.0

    for i in range(1, num_courses + 1):
        print(f"\n--- Course {i} ---")
        
        # Get and validate credit hours
        try:
            credits = float(input(f"Enter credit hours for Course {i}: "))
            if credits <= 0:
                print("Credit hours must be greater than 0. Skipping this course.")
                continue
        except ValueError:
            print("Invalid input for credit hours. Skipping this course.")
            continue

        # Get and validate grade
        grade = input(f"Enter letter grade for Course {i} (e.g., A, B+, C): ").strip().upper()
        
        if grade in grade_mapping:
            grade_point = grade_mapping[grade]
            # Quality Points = Grade Point * Credit Hours
            total_quality_points += grade_point * credits
            total_credits += credits
        else:
            print(f"Invalid grade '{grade}' entered. Skipping this course.")
            continue

    # Final CGPA calculation
    if total_credits > 0:
        cgpa = total_quality_points / total_credits
        print("\n======================================")
        print(f"Total Credit Hours: {total_credits}")
        print(f"Your Calculated CGPA is: {cgpa:.2f}")
        print("======================================")
    else:
        print("\nNo valid courses were entered to calculate CGPA.")

# Run the calculator
if __name__ == "__main__":
    calculate_cgpa()