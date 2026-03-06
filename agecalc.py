import tkinter as tk
from datetime import datetime

def calculate_age():
    name = entry_name.get()

    day = int(entry_day.get())
    month = int(entry_month.get())
    year = int(entry_year.get())

    birth_date = datetime(year, month, day)
    now = datetime.now()
 
    diff = now - birth_date
    
    years = now.year - birth_date.year
    if (now.month, now.day) < (birth_date.month, birth_date.day):
        years -= 1

    months = now.month - birth_date.month
    if months < 0:
        months += 12

    days = now.day - birth_date.day
    if days < 0:
        days += 30

 
    total_seconds = diff.seconds
    minutes = total_seconds // 60
    seconds = total_seconds % 60

    output = (
        f"Hi {name} !\n"
        f"You were born on {day}-{month}-{year}\n\n"
        f"Your Age is:\n"
        f"{years} Years {months} Months {days} Days\n"
        f"{minutes} Minutes {seconds} Seconds"
    )

    result.config(text=output)


root = tk.Tk()
root.title("Age Calculator")
root.geometry("500x400")
root.config(bg="#E3F2FD")
top = tk.Frame(root)
top.pack(padx=10,pady=5)

tk.Label(root, text="AGE CALCULATER ", font=("Arial", 20,'bold'),fg="#5B456C",bg="#E3F2FD").pack(pady=0)

tk.Label(root, text="Enter Your Name: ", font=("Arial", 12,"bold"),fg="#324353",bg="#E3F2FD").pack(pady=10)
entry_name = tk.Entry(root,font=("arial",12,"bold"),bg="#D8DAE8",)
entry_name.pack(pady=5)

tk.Label(root, text="Enter Birth Day :", font=("Arial", 12,"bold"),fg="#324353",bg="#E3F2FD").pack(pady=10)
entry_day = tk.Entry(root,font=("arial",12,"bold"),bg="#D8DAE8",)
entry_day.pack(pady=5)

tk.Label(root, text="Enter Birth Month :", font=("Arial", 12,"bold"),fg="#324353",bg="#E3F2FD").pack(pady=10)
entry_month = tk.Entry(root,font=("arial",12,"bold"),bg="#D8DAE8",)
entry_month.pack(pady=5)

tk.Label(root, text="Enter Birth Year :", font=("Arial", 12,"bold"),fg="#324353",bg="#E3F2FD").pack(pady=10)
entry_year = tk.Entry(root,font=("arial",12,"bold"),bg="#D8DAE8",)
entry_year.pack(pady=5)

tk.Button(root, text="Calculate Age",font=("areal",14,'bold'), command=calculate_age,bg="#6C7092",fg='white').pack(pady=20)
result = tk.Label(root, text="", font=("Arial", 16,'bold'),fg="#3C3F5F",bg="#E3F2FD")
result.pack(pady=20)

root.mainloop()