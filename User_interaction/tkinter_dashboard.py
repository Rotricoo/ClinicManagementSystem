import tkinter as tk


def create_report_row(parent, label, value):
    row = tk.Frame(parent, bg="#ffffff")
    row.pack(fill="x", pady=3)

    tk.Label(
        row,
        text=label,
        font=("Arial", 11, "bold"),
        bg="#ffffff",
        width=24,
        anchor="w",
    ).pack(side="left")

    tk.Label(
        row,
        text=value,
        font=("Arial", 11),
        bg="#ffffff",
        anchor="w",
        justify="left",
    ).pack(side="left", fill="x", expand=True)


def open_dashboard(clinic):
    window = tk.Tk()
    window.title("Daily Report Dashboard")
    window.geometry("620x460")
    window.configure(bg="#f4f6f8")

    report = clinic.daily_report(300)
    doctor_budget_text = "\n".join(report["doctor_budget_status"]) or "No doctors registered"

    tk.Label(
        window,
        text="Daily Report Dashboard",
        font=("Arial", 18, "bold"),
        bg="#f4f6f8",
        fg="#1f2937",
    ).pack(pady=(20, 5))

    tk.Label(
        window,
        text="Clinic activity summary for today",
        font=("Arial", 11),
        bg="#f4f6f8",
        fg="#4b5563",
    ).pack(pady=(0, 15))

    report_frame = tk.Frame(window, bg="#ffffff", padx=24, pady=20)
    report_frame.pack(padx=30, pady=10, fill="both", expand=True)

    if report["total_staff"] == 0 and report["total_patients"] == 0:
        tk.Label(
            report_frame,
            text="No staff or patients registered yet.",
            font=("Arial", 11),
            bg="#ffffff",
            anchor="w",
            justify="left",
        ).pack(side="left", fill="x", expand=True)
    else:
        create_report_row(report_frame, "Total staff", str(report["total_staff"]))
        create_report_row(report_frame, "Nurses", str(report["number_of_nurses"]))
        create_report_row(report_frame, "Doctors", str(report["number_of_doctors"]))
        create_report_row(report_frame, "Patients attended", str(report["total_patients_attended"]))
        create_report_row(report_frame, "Top nurse", report["top_nurse"])
        create_report_row(report_frame, "Doctor budget status", doctor_budget_text)
        create_report_row(report_frame, "Total patients", str(report["total_patients"]))
        create_report_row(report_frame, "VIP patients", str(report["number_of_vip_patients"]))

    tk.Button(
        window,
        text="Close",
        command=window.destroy,
        font=("Arial", 11),
        padx=18,
        pady=6,
    ).pack(pady=(5, 20))

    window.mainloop()
