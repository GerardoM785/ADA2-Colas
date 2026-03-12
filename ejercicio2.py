from collections import deque
import tkinter as tk
from tkinter import messagebox

class Cola:
    def __init__(self):
        self.items = deque()
        self.contador = 1  # número de atención

    def insertar(self):
        numero = self.contador
        self.items.append(numero)
        self.contador += 1
        return numero

    def atender(self):
        if len(self.items) > 0:
            return self.items.popleft()
        else:
            return None

    def __str__(self):
        return str(list(self.items))


# Diccionario de colas por servicio
servicios = {
    1: Cola(),
    2: Cola(),
    3: Cola()
}

def llegada_cliente():
    try:
        servicio = int(entry_servicio.get())
        if servicio in servicios:
            numero = servicios[servicio].insertar()
            messagebox.showinfo("Cliente agregado", 
                                f"Servicio {servicio}, número de atención {numero}")
            actualizar_labels()
        else:
            messagebox.showerror("Error", "Servicio no válido")
    except ValueError:
        messagebox.showerror("Error", "Ingrese un número de servicio válido")

def atender_cliente():
    try:
        servicio = int(entry_servicio.get())
        if servicio in servicios:
            numero = servicios[servicio].atender()
            if numero:
                messagebox.showinfo("Atendiendo", 
                                    f"Atendiendo cliente {numero} del servicio {servicio}")
            else:
                messagebox.showwarning("Advertencia", "No hay clientes en la cola")
            actualizar_labels()
        else:
            messagebox.showerror("Error", "Servicio no válido")
    except ValueError:
        messagebox.showerror("Error", "Ingrese un número de servicio válido")

def actualizar_labels():
    label_s1.config(text=f"Servicio 1: {servicios[1]}")
    label_s2.config(text=f"Servicio 2: {servicios[2]}")
    label_s3.config(text=f"Servicio 3: {servicios[3]}")

# Ventana principal
root = tk.Tk()
root.title("Sistema de Atención de Seguros")

tk.Label(root, text="Número de servicio (1-3):").grid(row=0, column=0, padx=10, pady=5)
entry_servicio = tk.Entry(root, width=10)
entry_servicio.grid(row=0, column=1, padx=10, pady=5)

tk.Button(root, text="Llegada Cliente (C)", command=llegada_cliente).grid(row=1, column=0, padx=10, pady=5)
tk.Button(root, text="Atender Cliente (A)", command=atender_cliente).grid(row=1, column=1, padx=10, pady=5)

label_s1 = tk.Label(root, text="Servicio 1: []")
label_s1.grid(row=2, column=0, columnspan=2, padx=10, pady=5)

label_s2 = tk.Label(root, text="Servicio 2: []")
label_s2.grid(row=3, column=0, columnspan=2, padx=10, pady=5)

label_s3 = tk.Label(root, text="Servicio 3: []")
label_s3.grid(row=4, column=0, columnspan=2, padx=10, pady=5)

root.mainloop()