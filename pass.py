import secrets
import string
import tkinter as tk


def make_pass():
  chars = string.ascii_letters + string.digits + '!@#$%'
  pwd = ''.join(secrets.choice(chars) for _ in range(12))

  entry.config(state='normal')  
  entry.delete(0, tk.END)
  entry.insert(0, pwd)
  entry.config(state='readonly') 


root = tk.Tk()
root.title('Password')

entry = tk.Entry(
    root, font=('Arial', 16), width=18, justify='center', state='readonly'
)
entry.pack(padx=20, pady=15)

btn = tk.Button(root, text='Create new', font=('Arial', 12), command=make_pass)
btn.pack(pady=(0, 15))

make_pass()
root.mainloop()
