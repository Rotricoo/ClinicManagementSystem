# Clinic Management System

A Python desktop application for managing clinic staff and patient records. Use the terminal menus to register people, log nurse activity, and export reports. The Tkinter dashboard shows staff and patient totals, the daily report, and a table of registered people.

This project was developed as a team assignment for **Introduction to Programming** at **Victoria University (VU)**.

![Clinic dashboard with staff and patient totals, a daily report, and six fictional records](docs/screenshots/clinic-dashboard.png)

## Get started on macOS

You need Python 3.10 or newer with Tkinter support. Open Terminal and run:

```bash
git clone https://github.com/Rotricoo/ClinicManagementSystem.git
cd ClinicManagementSystem
python3 main.py
```

From the main menu, enter **3** for **Reports**, then **4** for **Open dashboard**. Close the dashboard to return to the Reports menu. If Python reports that Tkinter is missing, run `python3 -m tkinter` to check whether your Python installation can open a Tk window.

On first launch, the app loads sample records. Changes made through the terminal menus are saved locally in `Storage/clinic_data.pkl`, a Python data file ignored by Git. The screenshots use fictional data, including an additional doctor added for the reporting example.

## What you can do

- Register nurses, doctors, patients, and VIP patients.
- Search by name and edit or delete records by ID.
- Record patient attendances for a nurse.
- View the daily report in the terminal or dashboard and export it as TXT or CSV.

## Daily report and export

From **Reports**, enter **1** for **View daily report**. The report counts registered staff and patients, sums the attendances recorded by nurses, and identifies the nurse with the most attendances. It also checks each doctor's shift budget against a limit of 300.

![Daily report in the terminal showing seven attendances and two different doctor budget results](docs/screenshots/daily-report.png)

In the same menu, enter **2** to export TXT or **3** to export CSV. At the path prompt, enter a filename such as `daily_report.csv` or an existing folder such as `.`. If you supply a folder, the app writes `daily_report.txt` or `daily_report.csv` inside it.

## Limitations

- This is a single-user coursework demo intended for fictional data. It stores data locally and has no login or encryption.
- Contact numbers must contain exactly ten digits. The dashboard requires a graphical environment.
- The current ID generator can reuse an ID after a record is deleted.

## Project structure

| Location | Responsibility |
| --- | --- |
| `main.py` | Application entry point and sample data |
| `Management/` | Clinic operations and report calculations |
| `People/` | Staff and patient classes |
| `Storage/` | Local data storage and report export |
| `User_interaction/` | Terminal menus and the Tkinter dashboard |
| `tests/` | Automated tests |

## Run tests

From the project folder, run:

```bash
python3 -m unittest discover -s tests -p "test_*.py"
```

## Team and contributions

**Rodrigo Souza** and **Henrique Alves** developed this project together. The team built a Python application that models clinic staff and patients and supports record management, daily reporting, and a Tkinter dashboard.
