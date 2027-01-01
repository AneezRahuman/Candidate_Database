
import json

# Create the candidate database
candidates = [
    {
        "name": "Alex",
        "age": 22,
        "degree": "Btech CSE",
        "experience": 2,
        "skills": ["Python", "SQL"],
        "expected_salary": 40000
    },
    {
        "name": "Sarah",
        "age": 23,
        "degree": "Btech IT",
        "experience": 3,
        "skills": ["Python", "Java"],
        "expected_salary": 50000
    }
]


# Save candidates into a JSON file
def save_candidates():
    with open("candidates.json", "w") as file:
        json.dump(candidates, file, indent=4)


# Load candidates from JSON
def load_candidates():
    try:
        with open("candidates.json", "r") as file:
            return json.load(file)

    except FileNotFoundError:
        return []

    except json.JSONDecodeError:
        print("Database file is empty or corrupted.")
        return []


# Add a new candidate
def add_candidate():
    try:
        name = input("Please enter your name: ")
        age = int(input("Please enter your age: "))
        degree = input("Please enter your degree: ")
        experience = float(input("Please enter your experience: "))
        expected_salary = float(input("Please enter your expected salary: "))

        skills_input = input("Please enter your skills separated by commas: ")
        skills = [skill.strip() for skill in skills_input.split(",")]

        candidate = {
            "name": name,
            "age": age,
            "degree": degree,
            "experience": experience,
            "skills": skills,
            "expected_salary": expected_salary
        }

        candidates.append(candidate)
        save_candidates()

        print("Candidate added successfully!")

    except ValueError:
        print("Invalid input! Please enter valid numerical values.")


# Display all candidates
def display_candidates():
    if not candidates:
        print("No candidates found.")
        return

    for candidate in candidates:
        print("-------------------------")
        print("Name:", candidate["name"])
        print("Age:", candidate["age"])
        print("Degree:", candidate["degree"])
        print("Experience:", candidate["experience"])
        print("Skills:", ", ".join(candidate["skills"]))
        print("Expected Salary:", candidate["expected_salary"])


# Search for a candidate
def search_candidates():
    search_name = input("Enter candidate name to search: ")

    found = False

    for candidate in candidates:
        if candidate["name"].lower() == search_name.lower():
            print("Candidate found!")
            print(candidate)
            found = True
            break

    if not found:
        print("No candidates found.")


# Main menu
def main():
    while True:
        print("\n===== CANDIDATE DATABASE =====")
        print("1. Add new candidate")
        print("2. Display candidates")
        print("3. Search candidates")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            add_candidate()

        elif choice == "2":
            display_candidates()

        elif choice == "3":
            search_candidates()

        elif choice == "4":
            print("Exiting Candidate Database...")
            break

        else:
            print("Invalid input! Try again.")


# Load saved database before starting
candidates = load_candidates()

if __name__ == "__main__":
    main()
