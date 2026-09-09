# Developer Notes

This file is a study map for the project. It explains where each part of the system lives and how the main logic moves between files.

It is not the final assessment documentation. It is mainly for Rodrigo and Henrique to understand the project structure and continue working together.

## Project Goal

The Clinic Management System manages clinic staff, patients, reports, and saved data.

The project uses:

- Classes
- Inheritance
- A manager/container class
- Terminal menus
- Input validation
- Pickle data storage
- A small Tkinter dashboard

## How The Program Starts

The program starts in:

```text
main.py
```

At the bottom of `main.py`, this code runs the program:

```python
if __name__ == "__main__":
    main()
```

This means: only run `main()` when `main.py` is executed directly.

The `main()` function creates or loads the clinic system:

```python
clinic = setup_clinic()
```

Then it keeps showing the main menu inside a `while True` loop.

## Main Program Flow

```text
main.py
└── setup_clinic()
    ├── load_data()
    └── ClinicManager()

main menu
├── Staff Management
├── Patient Management
├── Reports
└── Exit
```

The menu functions collect user input, create objects, and call `ClinicManager` methods.

`ClinicManager` stores the real data in two lists:

```python
self.staff_members = []
self.patients = []
```

## File Map

### `main.py`

This is the entry point of the program.

It contains:

- Main menu
- Staff menu
- Patient menu
- Report menu
- Input validation functions
- Daily report terminal display
- Program setup

Important functions:

- `main()`
- `setup_clinic()`
- `staff_menu(clinic)`
- `patient_menu(clinic)`
- `report_menu(clinic)`
- `display_daily_report(report)`
- `get_int_input(message)`
- `get_float_input(message)`
- `get_text_input(message)`
- `get_contact_input(message)`

### `Management/clinic_manager.py`

This file contains the `ClinicManager` class.

`ClinicManager` is the container class. It does not represent a person. It manages the people and the report data.

It handles:

- Adding staff
- Adding patients
- Displaying staff
- Displaying patients
- Searching by name
- Checking duplicate names
- Generating automatic IDs
- Creating the daily report

Important methods:

- `add_staff_member(staff_member)`
- `add_patient(patient)`
- `display_staff_members()`
- `display_patients()`
- `find_staff_by_name(name)`
- `find_patient_by_name(name)`
- `find_person_by_name(name)`
- `generate_id(prefix)`
- `daily_report(budget_amount)`

### `People/Staff/MedicalStaff/medical_staff.py`

This file contains the base staff class:

```python
class MedicalStaff:
```

This class stores information shared by all medical staff:

- Name
- Person ID
- Hours worked today

It also has:

- `add_worked_hours(hours)`
- `__str__()`

### `People/Staff/MedicalStaff/nurse.py`

This file contains:

```python
class Nurse(MedicalStaff):
```

`Nurse` inherits from `MedicalStaff`.

It reuses:

- Name
- Person ID
- Hours worked today

It adds:

- Patients attended today
- `record_patient_attended()`

### `People/Staff/MedicalStaff/doctor.py`

This file contains:

```python
class Doctor(MedicalStaff):
```

`Doctor` inherits from `MedicalStaff`.

It reuses:

- Name
- Person ID
- Hours worked today

It adds:

- Shift operational budget
- `check_budget(amount)`

### `People/Patient/patient.py`

This file contains:

```python
class Patient:
```

This is the base patient class.

It stores:

- Name
- Person ID
- Contact detail
- Number of visits

It also has:

- `add_visit()`
- `calculate_priority()`
- `__str__()`

### `People/Patient/vip_patient.py`

This file contains:

```python
class VIPPatient(Patient):
```

`VIPPatient` inherits from `Patient`.

It reuses:

- Name
- Person ID
- Contact detail
- Number of visits

It adds:

- Priority care tier

It also overrides:

- `calculate_priority()`

Override means the subclass replaces a method from the parent class with its own version.

### `Storage/storage_manager.py`

This file handles saving and loading the clinic data.

It uses `pickle`.

Important functions:

- `save_data(clinic)`
- `load_data()`

Saved data goes into:

```text
Storage/clinic_data.pkl
```

This file is ignored by Git because it is local generated data.

### `User_interaction/tkinter_dashboard.py`

This file contains the Tkinter dashboard.

Important functions:

- `open_dashboard(clinic)`
- `create_report_row(parent, label, value)`

The dashboard gets report data by calling:

```python
clinic.daily_report(300)
```

Then it displays the information in a small visual window.

## Class Map

```text
MedicalStaff
├── Nurse
└── Doctor

Patient
└── VIPPatient

ClinicManager
├── staff_members
└── patients
```

`Nurse` and `Doctor` inherit from `MedicalStaff`.

`VIPPatient` inherits from `Patient`.

`ClinicManager` does not inherit from these classes. It stores and manages their objects.

## Add Nurse Flow

```text
User chooses Add Nurse
└── main.py asks for name, hours, patients attended
    └── clinic.generate_id("NUR")
        └── Nurse object is created
            └── clinic.add_staff_member(nurse)
                └── save_data(clinic)
```

The same idea is used for doctors and patients.

## Search Flow

Search functions are inside `ClinicManager`.

The search is case-insensitive. This means:

```text
Maria
maria
MARIA
```

can find the same person.

The search currently expects the full name.

## ID Generation Flow

IDs are generated automatically using prefixes:

```text
NUR0001
DOC0001
PAT0001
VIP0001
```

The method `generate_id(prefix)` checks the existing IDs, finds the highest number for that prefix, and adds 1.

Example:

```text
Existing: NUR0009
Next:     NUR0010
```

## Duplicate Check Flow

Before adding a new staff member or patient, the system checks whether a person with the same name already exists.

This is done with:

```python
find_person_by_name(name)
```

That method checks both:

- Staff list
- Patient list

If a person with the same name is found, the terminal menu shows the existing person and asks whether it is the same person.

```text
yes -> cancel registration
no  -> continue registration with a new automatic ID
```

This gives the user more control because two different people can have the same name.

## Daily Report Flow

The daily report is created in:

```python
ClinicManager.daily_report()
```

It returns a dictionary with:

- Total staff
- Total patients
- Number of nurses
- Number of doctors
- Number of VIP patients
- Total patients attended
- Top nurse
- Doctor budget status

The terminal report is displayed by:

```python
display_daily_report(report)
```

The visual report is displayed by:

```python
open_dashboard(clinic)
```

## Persistence Flow

Persistence means saving data so it still exists after closing the program.

The project uses pickle:

```text
main.py
└── save_data(clinic)
    └── Storage/clinic_data.pkl
```

When the program starts, it tries to load existing data:

```text
main.py
└── setup_clinic()
    └── load_data()
```

If no saved file exists, the system starts empty.

## Current Decisions

- Sample data was removed from the final flow so the system starts clean.
- IDs are generated automatically to reduce user mistakes.
- Search ignores uppercase/lowercase differences.
- Duplicate names are confirmed with the user instead of being blocked automatically.
- Empty lists show fallback messages instead of returning nothing.
- Tkinter is simple because the assessment only requires a small dashboard.
- `main.py` still contains the menu functions for now to avoid a larger refactor near the end.

## Future Improvements

- Move terminal menu functions into `User_interaction/terminal_menu.py`.
- Add edit and delete options for staff and patients.
- Improve duplicate checks using more than the name, such as contact number or ID confirmation.
- Add partial search by name.
- Export daily reports to text or CSV.
- Improve the Tkinter dashboard with cards or tables.
- Add automated tests.
- Add screenshots to the README.
