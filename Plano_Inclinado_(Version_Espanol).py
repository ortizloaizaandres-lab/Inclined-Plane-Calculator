import math
import tkinter as tk
from tkinter import messagebox
def calcular(): #Funciones
        try:
            angulo = float(entry_angulo.get())
            masa = float(entry_masa.get())
            velocidad_inicial = float(entry_velocidad_inicial.get())
            coeficiente_rozamiento = float(entry_coeficiente_rozamiento.get())


            seno = lambda x: math.sin(x * 0.0174533)
            coseno = lambda x: math.cos(x * 0.0174533)

            formulaPx = masa * 9.80 * seno(angulo)
            formulaPy = masa * 9.80 * coseno(angulo)
            formulaFn = formulaPy 
            formulaFr = coeficiente_rozamiento * formulaFn
            formulaAceleracion = (formulaPx - formulaFr) / masa

            resultado = f"""
            La fuerza en x es: {formulaPx}
            La fuerza en y es: {formulaPy}
            La fuerza normal es: {formulaFn}
            La fuerza de rozamiento es: {formulaFr}
            La aceleracion es: {formulaAceleracion}
            """
            messagebox.showinfo("Resultados del Plano Inclinado", resultado)



            nueva_ventana = tk.Toplevel(ventana)
            nueva_ventana.title("Nuevo Ejercicio")
            tk.Label(nueva_ventana, text="¿Desea otro ejercicio?").pack(pady=10)
        
            def reiniciar():
                entry_angulo.delete(0, tk.END)
                entry_masa.delete(0, tk.END)
                entry_coeficiente_rozamiento.delete(0, tk.END)
                entry_velocidad_inicial.delete(0, tk.END)
                nueva_ventana.destroy()
        
            def salir():
                ventana.destroy()

            tk.Button(nueva_ventana, text="Sí", command=reiniciar).pack(side=tk.LEFT, padx=10, pady=10)
            tk.Button(nueva_ventana, text="No", command=salir).pack(side=tk.RIGHT, padx=10, pady=10)

        except ValueError:
            
            messagebox.showerror("Por favor, ingrese bien los datos.", "Recuerde usar puntos para decimales.")

ventana = tk.Tk()
ventana.title("Plano Inclinado")

tk.Label(ventana, text="Angulo (°):").pack()
entry_angulo = tk.Entry(ventana)
entry_angulo.pack()

tk.Label(ventana, text="Masa (kg):").pack()
entry_masa = tk.Entry(ventana)
entry_masa.pack()

tk.Label(ventana, text ="Coeficiente de rozamiento:").pack()
entry_coeficiente_rozamiento = tk.Entry(ventana)
entry_coeficiente_rozamiento.pack()

tk.Label(ventana, text="Velocidad inicial (m/s):").pack()
entry_velocidad_inicial = tk.Entry(ventana)
entry_velocidad_inicial.pack()  

tk.Button(ventana, text="Calcular", command=calcular).pack()

ventana.mainloop()