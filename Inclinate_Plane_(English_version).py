
import math
import tkinter as tk
from tkinter import messagebox

def calculate(): # Functions
        try:
            angle = float(entry_angle.get())
            mass = float(entry_mass.get())
            initial_velocity = float(entry_initial_velocity.get())
            friction_coefficient = float(entry_friction_coefficient.get())

            sine = lambda x: math.sin(x * 0.0174533)
            cosine = lambda x: math.cos(x * 0.0174533)

            formulaPx = mass * 9.80 * sine(angle)
            formulaPy = mass * 9.80 * cosine(angle)
            formulaFn = formulaPy
            formulaFr = friction_coefficient * formulaFn
            formulaAcceleration = (formulaPx - formulaFr) / mass

            result = f"""
            Force in x: {formulaPx}
            Force in y: {formulaPy}
            Normal force: {formulaFn}
            Friction force: {formulaFr}
            Acceleration: {formulaAcceleration}
            """
            messagebox.showinfo("Inclined Plane Results", result)

            new_window = tk.Toplevel(window)
            new_window.title("New Exercise")
            tk.Label(new_window, text="Would you like another exercise?").pack(pady=10)

            def reset():
                entry_angle.delete(0, tk.END)
                entry_mass.delete(0, tk.END)
                entry_friction_coefficient.delete(0, tk.END)
                entry_initial_velocity.delete(0, tk.END)
                new_window.destroy()

            def exit_program():
                window.destroy()

            tk.Button(new_window, text="Yes", command=reset).pack(side=tk.LEFT, padx=10, pady=10)
            tk.Button(new_window, text="No", command=exit_program).pack(side=tk.RIGHT, padx=10, pady=10)

        except ValueError:
            messagebox.showerror("Invalid Input", "Please enter valid values. Remember to use periods for decimal numbers.")

window = tk.Tk()
window.title("Inclined Plane")

tk.Label(window, text="Angle (°):").pack()
entry_angle = tk.Entry(window)
entry_angle.pack()

tk.Label(window, text="Mass (kg):").pack()
entry_mass = tk.Entry(window)
entry_mass.pack()

tk.Label(window, text="Friction Coefficient:").pack()
entry_friction_coefficient = tk.Entry(window)
entry_friction_coefficient.pack()

tk.Label(window, text="Initial Velocity (m/s):").pack()
entry_initial_velocity = tk.Entry(window)
entry_initial_velocity.pack()

tk.Button(window, text="Calculate", command=calculate).pack()

window.mainloop()