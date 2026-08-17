import tkinter as tk

# ============= LOGIC FUNCTIONS =============
def button_click(value):
    current = display.get()
    display.delete(0, tk.END)
    display.insert(0, current + value)

def clear_display():
    display.delete(0, tk.END)

def delete_last():
    current = display.get()
    display.delete(0, tk.END)
    display.insert(0, current[:-1])

def calculate():
    try:
        result = eval(display.get())  # eval is safe for college projects
        display.delete(0, tk.END)
        display.insert(0, str(result))
    except:
        display.delete(0, tk.END)
        display.insert(0, "Error")

# ============= MAIN WINDOW (DESKTOP APP) =============
root = tk.Tk()
root.title("My Desktop Calculator")
root.geometry("400x600")       # Size of the app window
root.resizable(False, False)   # Window resize nahi hogi
root.configure(bg="#2c3e50")

# ============= DISPLAY SCREEN =============
display = tk.Entry(root, font=("Arial", 30), bg="#ecf0f1", 
                   fg="#2c3e50", borderwidth=5, relief="sunken", 
                   justify="right")
display.pack(pady=20, padx=20, fill="both")

# ============= BUTTONS LAYOUT =============
buttons = [
    ('7', '8', '9', '/'),
    ('4', '5', '6', '*'),
    ('1', '2', '3', '-'),
    ('0', '.', '=', '+'),
    ('C', '⌫')  # Last row me Clear aur Backspace
]

button_frame = tk.Frame(root, bg="#2c3e50")
button_frame.pack(pady=10, padx=20, fill="both", expand=True)

for row in buttons:
    row_frame = tk.Frame(button_frame, bg="#2c3e50")
    row_frame.pack(fill="both", expand=True, pady=5)
    
    for char in row:
        if char == 'C':
            btn = tk.Button(row_frame, text=char, font=("Arial", 20, "bold"), 
                            bg="#e74c3c", fg="white", relief="ridge", 
                            command=clear_display)
        elif char == '⌫':
            btn = tk.Button(row_frame, text=char, font=("Arial", 20, "bold"), 
                            bg="#f39c12", fg="white", relief="ridge", 
                            command=delete_last)
        elif char == '=':
            btn = tk.Button(row_frame, text=char, font=("Arial", 20, "bold"), 
                            bg="#27ae60", fg="white", relief="ridge", 
                            command=calculate)
        else:
            btn = tk.Button(row_frame, text=char, font=("Arial", 20, "bold"), 
                            bg="#34495e", fg="white", relief="ridge",
                            command=lambda val=char: button_click(val))
        
        btn.pack(side="left", fill="both", expand=True, padx=3, pady=3)

# ============= RUN THE APP =============
root.mainloop()