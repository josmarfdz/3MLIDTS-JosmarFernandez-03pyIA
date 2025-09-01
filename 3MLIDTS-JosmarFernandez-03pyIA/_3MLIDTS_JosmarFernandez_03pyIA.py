import tkinter as tk
from tkinter import messagebox

# Ventana
ventana = tk.Tk()
ventana.title("Conversor basico de temperatura")

# Metodos
def Calcular_temps():
    valores = [tbCelsius.get(), tbFarenheit.get(), tbKelvin.get()]
    llenos = sum(1 for v in valores if v.strip() != "")

    if llenos == 0:
        messagebox.showwarning("Advertencia", "No se puede dejar en blanco")
        return
    elif llenos > 1:
        messagebox.showwarning("Advertencia", "Ingrese solo un valor en uno de los campos")
        return

    try:
        if tbCelsius.get():
            ce = float(tbCelsius.get())
            fa = (ce * 9/5) + 32
            ke = ce + 273.15
            tbFarenheit.delete(0, tk.END)
            tbFarenheit.insert(0, str(round(fa, 2)))
            tbKelvin.delete(0, tk.END)
            tbKelvin.insert(0, str(round(ke, 2)))

        elif tbFarenheit.get():
            fa = float(tbFarenheit.get())
            ce = (fa - 32) * 5/9
            ke = ce + 273.15
            tbCelsius.delete(0, tk.END)
            tbCelsius.insert(0, str(round(ce, 2)))
            tbKelvin.delete(0, tk.END)
            tbKelvin.insert(0, str(round(ke, 2)))

        elif tbKelvin.get():
            ke = float(tbKelvin.get())
            ce = ke - 273.15
            fa = (ce * 9/5) + 32
            tbCelsius.delete(0, tk.END)
            tbCelsius.insert(0, str(round(ce, 2)))
            tbFarenheit.delete(0, tk.END)
            tbFarenheit.insert(0, str(round(fa, 2)))

    except ValueError:
        messagebox.showerror("Error", "Ingrese valores numericos vaidos")

def Limpiar():
    tbCelsius.delete(0, tk.END)
    tbFarenheit.delete(0, tk.END)
    tbKelvin.delete(0, tk.END)
    messagebox.showinfo("Limpiar", "Se borraron los valores de los campos")

# Etiquetas
tk.Label(ventana, text="Celsius :").grid(row=0, column=0, padx=10, pady=10)
tk.Label(ventana, text="Fahrenheit :").grid(row=1, column=0, padx=10, pady=10)
tk.Label(ventana, text="Kelvin :").grid(row=2, column=0, padx=10, pady=10)

# Entradas
tbCelsius = tk.Entry(ventana)
tbFarenheit = tk.Entry(ventana)
tbKelvin = tk.Entry(ventana)

tbCelsius.grid(row=0, column=1, padx=10, pady=10)
tbFarenheit.grid(row=1, column=1, padx=10, pady=10)
tbKelvin.grid(row=2, column=1, padx=10, pady=10)

# Botones
btnCalcular = tk.Button(ventana, text="Calcular", command=Calcular_temps)
btnLimpiar = tk.Button(ventana, text="Limpiar", command=Limpiar)

btnCalcular.grid(row=3, column=0, columnspan=2, pady=10)
btnLimpiar.grid(row=4, column=0, columnspan=2, pady=10)

ventana.mainloop()
