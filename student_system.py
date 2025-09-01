students = [
    {"name": "Tobias Fors", "email": "tobias.fors@yh.nackademin.se", "age": 30, "student_id": 11230,
     "grades": {"Pythonprogrammering 1": 1, "Databasteknik": 4}},
    {"name": "Karin Börjell", "email": "karin.borjell@yh.nackademin.se", "age": 32, "student_id": 11231,
     "grades": {"Pythonprogrammering 1": 1, "Pythonprogrammering 2": 3}},
    {"name": "Daniel Eliasson", "age": 29, "email": "daniel.eliasson@yh.nackademin.se", "student_id": 11233,
     "grades": {"Pythonprogrammering 1": 1, "Affärsmannaskap": 2}},
    {"name": "Magdalena Andersson", "age": 50, "email": "magdalena.andersson@yh.nackademin.se", "student_id": 11234,
     "grades": {"Pythonprogrammering 1": 1, "Webbramverk inom python": 5}},
]

"""
Student Management System

A terminal-based application for managing student records including
personal information and grades across multiple courses.

Features:
- Add, remove, and list students
- View student details and grades
- Input validation and error handling
"""


def mainmenu():
    """
    Display the main menu and handle user navigation.
    
    Provides options to list, add, remove students or exit the program.
    Continues running until user chooses to exit.
    """
    running = True
    while running:
        print("\nWelcome to the greatest student system in the world.")
        print("what would you like to do?")
        print("[q] - Exit")
        print("[0] - List all students from the registry")
        print("[1] - Add a student to the registry")
        print("[2] - Remove a student from the registry")

        # User gets this question when making choices in the menu above
        choice = input("\nWhat would you like to do? ")

        # If user chooses q it quits the program
        if choice == "q":
            print("Goodbye, Thank you for using the student system!")
            running = False  # Exit the main loop

        # Option for showing the list of students and error handles if user doesn't input the valid choices
        elif choice == "0":
            try:
                list_students()
            except:
                print("Error when listing students, try agian please.")

        # Option for showing the new students added to the list and error handles if user doesn't input the valid choices
        elif choice == "1":
            try:
                add_student()
            except:
                print("Error when addding a student, try agian please.")

        # Option for removing students from the list error handles if user doesn't input the valid choices
        elif choice == "2":
            try:
                remove_student()
            except:
                print("Error when removing a student, try agian please.")

        # Other than invalid inputs this message shows up
        else:
            print("Wrong choice, Try agian")

def list_students():
    """
    Display all students and allow selection for detailed view.
    
    Shows a numbered list of students with their ID and name.
    User can select a student to view details or go back to main menu.
    """
    while True:
        print("[q] Go back")  # Display the option to go back

        if not students:  # Checks if the students list is empty
            print("No students available.")
        else:
            # If there are students, list of them with their index and details is displayed
            for index, student in enumerate(students):
                print(f"[{index}] ID: {
                      student['student_id']} - {student['name']}")

        # Prompt the user to choose a student or go back
        student_selection = input("\nChoose a student: ")

        if student_selection == "q":  # If the user chooses 'q', go back to previous menu
            return

        if student_selection.isdigit():  # Check if the input is a valid digit
            # Convert the user input to an integer to use as an index
            selection_index = int(student_selection)
            # Checks if the index is within the valid range
            if 0 <= selection_index < len(students):
                # The student_menu function is called with the selected index
                student_menu(selection_index)
            else:
                print("Wrong choice, please try again")


def student_menu(index):
    """
    Display individual student menu with options to view grades or personal info.
    
    Args:
        index (int): Index of the student in the students list
    """
    try:  # Error handle
        student = students[index]  # Access the student using the index.
    except:
        # If the index is wrong it prints the message and exit the function.
        print("No student with {index} was found.")
        return

    while True:
        try:
            # Error handles so attempting to retrieve the student's name
            name = student["name"]
        except:
            print("Name is missing in the data.")
            return

        # Displays student menu options
        print(f"\nStudent: {name}")
        print("[q] Go back")
        print("[0] Show summary of grades")
        print("[1] List personal information")

        # User gets to choose in the menu
        choice = input("\nWhat would you like to do? ")

        if choice == "q":  # User gets the option to go to previous menu
            return

        elif choice == "0":
            try:  # Attempt to retrieve and display the student's grades
                print(f"\n{student['name']} Grades:")
                # Retrieve the "grades" dictionary from the student, using .get() to avoid errors
                grades = student.get("grades")
                if grades:
                    for course, grade in grades.items():
                        # Print each course and its grade in the format 'course : grade'
                        print(f"{course} : {grade}")
                else:
                    print("\nNo grades is available.")
            except:  # If the grades are missing, print "No grades is available"
                print("Can't display the grades, try again")

        elif choice == "1":  # Display the student's personal information
            print("\nStudent Information:")
            student_information = ["name", "student_id", "email", "age"]
            for key in student_information:
                if key in student:
                    # name, student_id, email and age will be with big letters in the display
                    print(f"{key.capitalize()}: {student[key]}")

            # Add grades to personal information
            grades = student.get("grades")
            if grades:  # Check if there are grades in the dictionary
                print("Grades:")
                for course, grade in grades.items():
                    print(f"{course} : {grade}")
            else:
                print("\nNo grades available.")

            # User get the option to press Enter to continue
            input("\nPress enter to continue ")

        else:
            print(
                "Invalid choice. Please enter 0 or 1 to select an option, or 'q' to go back.")


def add_student():  # Function to add a new student
    print("\nAdding a student:")
    while True:  # Loop to get students name and ensure that no name is empty
        name = input("Enter the student's name: ")
        if name:  # If a valid name is enterted user exits the loop
            break
        print("Student's name cannot be empty. Please, try again.")

    while True:  # The loop makes sure that the student id is numeric
        # Ask for the student ID and convert it to an integer
        student_id_input = input("Enter the student's ID: ")
        if student_id_input.isdigit():
            # Checks if the entered student ID already exists in the list 'students'
            student_id = int(student_id_input)
            if not any(student["student_id"] == student_id for student in students):
                break  # Exit the loop when a Id that is numeric is enterd
            print("A student with this ID already exists.")
        else:
            print("Please enter a numeric value for student ID.")

    while True:  # Loop to get a valid email address and ensure it contains '@' and '.'
        email = input("Enter the student's email: ")
        if '@' in email and '.' in email:  # Checks if the valid symbol include in the email format
            break
        print("Invalid email format. The email must include a '@' and '.' to be valid. Please, try again.")

    # Loop to get age that is greater than 0
    while True:
        try:
            age = int(input("Enter the student's age: "))
            if age > 0:  # Age has to be greater than 0
                break
            print("Age must be a positive number.")
        except:
            print("Please enter a numeric value for age.")

    # These courses are the only ones a student can have grades for based on what other students have as courses in the dictionary on "students"
    valid_courses = ["Pythonprogrammering 1", "Pythonprogrammering 2", "Databasteknik", "Affärsmannaskap",
                     "Webbramverk inom python"]
    grades = {}  # Store the courses and their respective grades for a student in a dictionary
    while True:  # This starts an infinite loop until the user enters a valid course.
        # Front display for Valid courses will print out
        print("\nValid courses:")
        for course in valid_courses:  # This loop iterates through each course
            print(f"- {course}")

        course = input("Enter the course: ")
        if course in valid_courses:  # This checks whether the course entered by the user is valid and if it is its proceeds to ask about grades
            while True:
                try:
                    # The input is immediately converted into an integer.
                    grade = int(input(f"Enter the grade for {course} (1-5): "))
                    if 1 <= grade <= 5:
                        grades[course] = grade
                        # The inner while True loop is exited after a valid grade is entered.
                        break
                    else:
                        print("Grade must be between 1 and 5.")
                except ValueError:
                    print("Please enter a numeric value for the grade.")
            # This exits the outer while True loop once a valid course has been selected and a valid grade has been entered.
            break
        else:  # If the entered course is not in the valid_courses list, the program prints "Invalid course. Please choose a valid one." and prompts the user again
            print("Invalid course. Please choose a valid one.")

    # Adding the student's details to the student list which is name, email, age, student_id and grades
    students.append({"name": name, "email": email, "age": age,
                    "student_id": student_id, "grades": grades})
    print("Student added successfully to the system.")
    # User gets to press enter to go back to the menu before continuing.
    input("Press Enter to go back to the menu")

# This function removes a student from the "students" list based on a given student ID.


def remove_student():

    print("\nRemoving a student:")
    random_con = True  # True until loops is valid
    # This loop will continue until a valid student ID (integer) is entered.
    while random_con:
        try:
            student_id = int(input("Enter the student ID to remove "))
            random_con = False  # If its valid and succuessfull it exit the loop
        except:
            print(
                "Invalid choice. Please enter a valid Student id to remove from the list")

    # This variable is used to check whether a student with the provided ID was found.
    found = False
    # Check if the current student's ID matches the entered ID.
    for index, student in enumerate(students):
        if student["student_id"] == student_id:
            found = True  # This sets up that the ID was found
            # Remove the student from the list using the index.
            del students[index]
            print(f"Student {student['name']
                             } has been removed from the registry.")
            input("Print enter to continue ")

    if not found:  # If the student ID was not found, print a message informing the user.
        print(f"No student found with ID {student_id}")
        # User gets to press enter before continuing.
        input("Press enter to continue ")


# The entry point of the script. If the script is run directly, this code will execute.
if __name__ == "__main__":
    mainmenu()  # Calls a function mainmenu() which is the start of this program
