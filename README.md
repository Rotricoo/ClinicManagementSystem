# Clinic Management System

Clinic Management System is a Python assessment project for managing medical staff, patients, daily clinic activity, and saved clinic data.

The project uses object-oriented programming, inheritance, terminal menus, input validation, pickle persistence, and a small Tkinter dashboard for the daily report.

## Features

- Add and manage nurses and doctors
- Add and manage regular and VIP patients
- Automatically generate IDs for staff and patients
- Search staff and patients by name
- Record patients attended by nurses
- Generate a daily clinic report
- Save and load clinic data with pickle
- View the daily report in the terminal or in a Tkinter dashboard
- Validate required text, numbers, contact numbers, and empty inputs

## Project Structure

```text
Clinic Management System/
├── Management/
│   └── clinic_manager.py
├── People/
│   ├── Patient/
│   │   ├── patient.py
│   │   └── vip_patient.py
│   └── Staff/
│       └── MedicalStaff/
│           ├── medical_staff.py
│           ├── nurse.py
│           └── doctor.py
├── Storage/
│   └── storage_manager.py
├── User_interaction/
│   ├── terminal_menu.py
│   └── tkinter_dashboard.py
├── main.py
└── README.md
```

## Main Classes

- `MedicalStaff`: base class for shared staff information
- `Nurse`: subclass of `MedicalStaff`, tracks attended patients
- `Doctor`: subclass of `MedicalStaff`, checks shift budget
- `Patient`: base class for patient information and visits
- `VIPPatient`: subclass of `Patient`, overrides priority behavior
- `ClinicManager`: stores and manages staff, patients, IDs, search, and reports

## Data Storage

Clinic data is saved locally with pickle in:

```text
Storage/clinic_data.pkl
```

This file is ignored by Git because it is generated local data.

## Daily Report

The daily report includes:

- Total staff
- Number of nurses
- Number of doctors
- Total patients attended by nurses
- Top nurse
- Doctor budget status
- Total patients
- Number of VIP patients

## Technologies Used

- Python
- Object-oriented programming
- Inheritance
- Pickle
- Tkinter
- Git and GitHub

## Current Limitations / Future Improvements

- Move terminal menu functions into `User_interaction/terminal_menu.py` to keep `main.py` smaller.
- Improve the Tkinter dashboard with summary cards and a more visual layout.
- Add edit and delete options for staff and patients.
- Export the daily report to a text or CSV file.
- Add automated tests for class behavior, ID generation, persistence, and reports.