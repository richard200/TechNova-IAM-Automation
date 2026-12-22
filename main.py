import csv
# import os
import re
from datetime import datetime


VALID_DEPARTMENTS = {
    "IT",
    "HR",
    "Finance",
    "Engineering",
    "Marketing"
}

JOB_TITLE_GROUPS = {
    "IT Director": "APP-IT-Admins",
    "Security Analyst": "APP-Security-Analysts",
    "System Administrator": "APP-System-Admins",
    "HR Manager": "APP-HR-Managers",
    "HR Specialist": "APP-HR-Staff",
    "Finance Manager": "APP-Finance-Managers",
    "Financial Analyst": "APP-Finance-Analysts",
    "Software Engineer": "APP-Developers",
    "Software Developer": "APP-Developers",
    "DevOps Engineer": "APP-DevOps",
    "Marketing Manager": "APP-Marketing-Managers",
    "Marketing Specialist": "APP-Marketing-Staff"
}

DEPARTMENT_JOB_TITLES = {
    "IT": [
        "IT Director",
        "Security Analyst",
        "System Administrator"
    ],

    "HR": [
        "HR Manager",
        "HR Specialist"
    ],

    "Finance": [
        "Finance Manager",
        "Financial Analyst"
    ],

    "Engineering": [
        "Software Engineer",
        "Software Developer",
        "DevOps Engineer"
    ],

    "Marketing": [
        "Marketing Manager",
        "Marketing Specialist"
    ]
}






def log_action(action, employee_email, details):

    timestamp = datetime.now().astimezone().isoformat()

    with open("audit.log", "a") as file:

        file.write(
            f"{timestamp} | {action} | "
            f"{employee_email} | {details}\n"
        )

    print("Audit log updated.")

        
 
def validate_department(department):

    if department not in VALID_DEPARTMENTS:
        return False

    return True
 

def validate_job_title(department, job_title):

    if department not in DEPARTMENT_JOB_TITLES:
        return False

    if job_title not in DEPARTMENT_JOB_TITLES[department]:
        return False

    return True
 
def validate_email(email):

    pattern = r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"

    if re.match(pattern, email):
        return True

    return False


def validate_name(name):
    pattern = r"^[A-Za-z]+([ '-][A-Za-z]+)*$"

    if re.match(pattern, name.strip()):
        return True

    return False


def initialize_employee_file():

    try:
        with open("employees.csv", "r") as file:
            pass

    except FileNotFoundError:

        with open("employees.csv", "w", newline="") as file:

            fieldnames = [
                "first_name",
                "last_name",
                "email",
                "department",
                "job_title",
                "status",
                "access_group"
            ]

            writer = csv.DictWriter(file, fieldnames=fieldnames)

            writer.writeheader()

        print("Employee database created.")
     

def employee_exists(email):

    with open("employees.csv", "r") as file:

        reader = csv.DictReader(file)

        for employee in reader:

            if employee["email"] == email:
                return True

    return False




def add_employee(first_name, last_name, email, department, job_title):

    if not validate_name(first_name) or not validate_name(last_name):

        print("First name and last name are required.")

        log_action(
        "EMPLOYEE_CREATION_FAILED",
        email,
        "Missing employee name."
        )

        return


    # Validate department
    if not validate_department(department):
        print("Invalid department. Employee not added.")

        log_action(
        "EMPLOYEE_CREATION_FAILED",
        email,
        f"Invalid department: {department}"
        )

        return

    # Validate job title against department
    if not validate_job_title(department, job_title):

        print("Invalid job title for this department.")

        log_action(
        "EMPLOYEE_CREATION_FAILED",
        email,
        f"Invalid job title: {job_title} for department: {department}"
        )

        return

    if not validate_email(email):

        print("Invalid email address.")

        log_action(
        "EMPLOYEE_CREATION_FAILED",
        email,
        "Invalid email format."
        )

        return

    # Step 1: Check if employee already exists
    if employee_exists(email):
        print("Employee already exists.")
        
        log_action(
            "EMPLOYEE_CREATION_FAILED",
            email,
            "Duplicate employee attempt."
        )
        return

    # Step 2: Find the employee's access group
    access_group = JOB_TITLE_GROUPS.get(job_title)

    if access_group is None:
        print("No access group found for this job title.")
        return

    # Step 3: Prepare employee information
    employee = {
        "first_name": first_name,
        "last_name": last_name,
        "email": email,
        "department": department,
        "job_title": job_title,
        "status": "Active",
        "access_group": access_group
    }

    # Step 4: Add employee to CSV file
    with open("employees.csv", "a", newline="") as file:

        writer = csv.DictWriter(file, fieldnames=employee.keys())

        writer.writerow(employee)

    # Step 5: Record the action
    log_action(
        "EMPLOYEE_CREATED",
        email,
        f"Department: {department}, Access Group: {access_group}"
    )

    print("Employee successfully added.")


# add_employee(
#     "Peter",
#     "Kamau",
#     "peter.kamau@technova.test",
#     "Engineering",
#     "Software Engineer"
# )


def update_employee(email, new_department, new_job_title):

    # Validate email
    if not validate_email(email):
        print("Invalid email address.")

        log_action(
            "EMPLOYEE_UPDATE_FAILED",
            email,
            "Invalid email format."
        )
        return

    # Validate department
    if not validate_department(new_department):
        print("Invalid department. Employee not updated.")

        log_action(
            "EMPLOYEE_UPDATE_FAILED",
            email,
            f"Invalid department: {new_department}"
        )
        return

    # Validate job title
    if not validate_job_title(new_department, new_job_title):
        print("Invalid job title for this department.")

        log_action(
            "EMPLOYEE_UPDATE_FAILED",
            email,
            f"Invalid job title: {new_job_title}"
        )
        return

    # Find the new access group
    new_access_group = JOB_TITLE_GROUPS.get(new_job_title)

    if new_access_group is None:
        print("No access group found for this job title.")

        log_action(
            "EMPLOYEE_UPDATE_FAILED",
            email,
            "No access group found."
        )
        return

    # Read employee records
    employees = []
    employee_found = False

    with open("employees.csv", "r") as file:
        reader = csv.DictReader(file)

        for employee in reader:

            if employee["email"] == email:

                employee_found = True

                if employee["status"] == "Inactive":
                    print("Cannot update an inactive employee.")

                    log_action(
                        "EMPLOYEE_UPDATE_FAILED",
                        email,
                        "Attempted to update an inactive employee."
                    )
                    return

                # Update only the matching employee
                employee["department"] = new_department
                employee["job_title"] = new_job_title
                employee["access_group"] = new_access_group

            employees.append(employee)

    # Check whether employee exists
    if not employee_found:
        print("Employee not found.")

        log_action(
            "EMPLOYEE_UPDATE_FAILED",
            email,
            "Employee does not exist."
        )
        return

    # Rewrite CSV file
    with open("employees.csv", "w", newline="") as file:
        fieldnames = employees[0].keys()

        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(employees)

    # Record the change
    log_action(
        "EMPLOYEE_UPDATED",
        email,
        f"New Department: {new_department}, "
        f"New Job Title: {new_job_title}, "
        f"New Access Group: {new_access_group}"
    )

    print("Employee successfully updated.")



def remove_employee(email):

    # Validate email
    if not validate_email(email):
        print("Invalid email address.")

        log_action(
            "EMPLOYEE_REMOVAL_FAILED",
            email,
            "Invalid email address."
        )
        return

    employees = []
    employee_found = False

    # Read employee records
    with open("employees.csv", "r") as file:
        reader = csv.DictReader(file)

        for employee in reader:

            if employee["email"] == email:

                employee_found = True

                if employee["status"] == "Inactive":
                    print("Employee is already inactive.")

                    log_action(
                        "EMPLOYEE_REMOVAL_FAILED",
                        email,
                        "Employee is already inactive."
                    )
                    return

                # Deactivate only the matching employee
                employee["status"] = "Inactive"
                employee["access_group"] = ""

            employees.append(employee)

    # Check whether employee exists
    if not employee_found:
        print("Employee not found.")

        log_action(
            "EMPLOYEE_REMOVAL_FAILED",
            email,
            "Employee does not exist."
        )
        return

    # Rewrite CSV file
    with open("employees.csv", "w", newline="") as file:
        fieldnames = employees[0].keys()

        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(employees)

    # Record the action
    log_action(
        "EMPLOYEE_REMOVED",
        email,
        "Employee marked inactive and assigned access group cleared."
    )

    print("Employee successfully deactivated.")




def main():


    while True:

        print("\n===== TechNova IAM Automation =====")
        print("1. Add Employee")
        print("2. Update Employee")
        print("3. Remove Employee")
        print("4. Exit")

        choice = input("Choose an option: ")

        if choice == "1":

            first_name = input("First name: ")
            last_name = input("Last name: ")
            email = input("Email: ")
            department = input("Department: ")
            job_title = input("Job title: ")

            add_employee(
                first_name,
                last_name,
                email,
                department,
                job_title
            )

        elif choice == "2":

            email = input("Employee email: ")
            department = input("New department: ")
            job_title = input("New job title: ")

            update_employee(email, department, job_title)

        elif choice == "3":

            email = input("Employee email: ")

            remove_employee(email)

        elif choice == "4":

            print("Exiting IAM Automation.")
            break

        else:

            print("Invalid option. Please choose 1, 2, 3, or 4.")


if __name__ == "__main__":
    initialize_employee_file()
    main()

# update_employee(
#     "peter.kamau@technova.test",
#     "Engineering",
#     "DevOps Engineer"
# )

# remove_employee("peter.kamau@technova.test")
# remove_employee("richard.mwaiwo@technova.test")