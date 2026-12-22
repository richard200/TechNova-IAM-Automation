# TechNova IAM Automation

A Python-based Identity and Access Management (IAM) lifecycle automation simulator that demonstrates employee onboarding, role changes, and offboarding using Joiner–Mover–Leaver (JML) workflows.

## Project Overview

Organizations need a reliable way to manage employee identities and access permissions throughout the employee lifecycle.

This project simulates an enterprise IAM environment for a fictional company, TechNova Solutions. It automates common identity management operations using Python and CSV files, with access groups assigned according to employee job responsibilities.

The project demonstrates how IAM principles such as Role-Based Access Control (RBAC), least privilege, input validation, and audit logging can be applied through automation.

## Features

### 1. Employee Onboarding (Joiner)
- Create new employee records.
- Validate employee names, email addresses, departments, and job titles.
- Prevent duplicate employee accounts.
- Automatically assign access groups based on job titles.
- Set newly created employees to Active status.

### 2. Employee Updates (Mover)
- Update employee departments and job titles.
- Automatically update assigned access groups when job responsibilities change.
- Validate department and job-title combinations.
- Prevent updates to inactive employees.
- Reject updates for nonexistent employees.

### 3. Employee Offboarding (Leaver)
- Deactivate existing employee records.
- Clear assigned access groups when an employee is deactivated.
- Prevent repeated deactivation.
- Validate email addresses before processing removal requests.

### 4. Audit Logging
- Record successful and failed IAM operations.
- Capture timestamps, employee email addresses, action types, and operation details.
- Use ISO 8601 timestamps with timezone offsets.

### 5. Input Validation and Error Handling
- Validate employee names and email formats.
- Restrict departments to predefined values.
- Ensure job titles match their respective departments.
- Detect duplicate employee records.
- Initialize the employee CSV file if it does not exist.

## Technologies Used

- **Python 3**
- CSV file handling
- Regular expressions (`re`)
- Python `datetime` module
- Git and GitHub

## Project Structure

```text
TechNova-IAM-Automation/
│
├── main.py          # Main application and IAM workflows
├── employees.csv    # Employee records and assigned access groups
├── audit.log        # IAM activity logs (generated locally)
├── README.md        # Project documentation
└── .gitignore       # Files excluded from version control
```

## How to Run

### Prerequisites
- Python 3 installed.
- Git (optional, for cloning the repository).

### Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/TechNova-IAM-Automation.git
```

Navigate into the project directory:

```bash
cd TechNova-IAM-Automation
```

Run the application:

```bash
python main.py
```

The application displays an interactive menu:

```text
===== TechNova IAM Automation =====
1. Add Employee
2. Update Employee
3. Remove Employee
4. Exit

Choose an option:
```

Select an operation and follow the prompts.

## Access Group Mapping

Employee access groups are assigned according to job titles.

Examples:

| Job Title | Assigned Access Group |
|---|---|
| IT Director | APP-IT-Admins |
| Security Analyst | APP-Security-Analysts |
| HR Manager | APP-HR-Managers |
| Finance Analyst | APP-Finance-Analysts |
| Software Engineer | APP-Developers |
| DevOps Engineer | APP-DevOps |
| Marketing Manager | APP-Marketing-Managers |

This mapping demonstrates a basic RBAC approach in which access-group assignments depend on employee responsibilities.

## Security Concepts Demonstrated

- Identity Lifecycle Management (Joiner–Mover–Leaver)
- Role-Based Access Control (RBAC)
- Least Privilege
- Identity Provisioning Concepts
- Access Group Management
- Input Validation
- Account Deactivation
- Audit Logging
- Python Automation

## Testing

The application was tested against common IAM lifecycle scenarios, including:

- Successful employee creation.
- Invalid employee information.
- Duplicate employee detection.
- Invalid department and job-title combinations.
- Successful employee role changes.
- Automatic access-group updates.
- Attempts to update inactive employees.
- Successful employee deactivation.
- Attempts to deactivate nonexistent or already inactive employees.
- Successful and failed audit log entries.
- Repeated menu operations within one session.

## Limitations

This project is a local IAM simulation intended for learning and demonstration purposes.

- Employee records are stored in CSV files rather than an enterprise identity database.
- Access-group assignments are simulated and do not provision actual permissions.
- The application does not connect to Microsoft Entra ID or other identity providers.
- Email validation checks formatting but does not verify mailbox ownership or existence.
- The audit log is a local file and does not provide tamper-resistant enterprise logging.
- The application does not implement administrator authentication or authorization.

## Future Improvements

Potential extensions include:

- Integrating Microsoft Entra ID using Microsoft Graph API.
- Automating actual user and group provisioning.
- Implementing administrator authentication and authorization.
- Adding MFA-related account management workflows.
- Migrating employee records to a relational database.
- Implementing stronger, centralized audit logging.

## Author

Richard Ngeti

Cybersecurity | Identity and Access Management | Python Automation
