from collections import deque
import tkinter as tk
from tkinter import messagebox

class Cola:
    def __init__(self):
        self.items = deque()

    def esta_vacia(self):
        return len(self.items) == 0

    def insertar(self, dato):
        self.items.append(dato)

    def atender(self):
        if not self.esta_vacia():
            return self.items.popleft()
        else:
            return None

    def __len__(self):
        return len(self.items)

    def __iter__(self):
        return iter(self.items)


def sumar_colas(colaA, colaB):
    colaResultado = Cola()
    for a, b in zip(colaA.items, colaB.items):
        colaResultado.insertar(a + b)
    return colaResultado


def dibujar_cola(canvas, cola, x, color):
    canvas.delete("all")
    rect_width = 60
    rect_height = 30
    spacing = 5
    y = 300
    for num in cola.items:
        canvas.create_rectangle(x, y - rect_height, x + rect_width, y, fill=color)
        canvas.create_text(x + rect_width/2, y - rect_height/2, text=str(num), fill="white")
        y -= rect_height + spacing


def agregar_a():
    try:
        num = int(entry_a.get())
        colaA.insertar(num)
        dibujar_cola(canvas_a, colaA, 10, "blue")
        actualizar_resultado()
    except ValueError:
        messagebox.showerror("Error", "Ingrese un número válido en Cola A")


def agregar_b():
    try:
        num = int(entry_b.get())
        colaB.insertar(num)
        dibujar_cola(canvas_b, colaB, 10, "green")
        actualizar_resultado()
    except ValueError:
        messagebox.showerror("Error", "Ingrese un número válido en Cola B")


def actualizar_resultado():
    global colaR
    colaR = sumar_colas(colaA, colaB)
    dibujar_cola(canvas_r, colaR, 10, "red")


# Ventana principal
root = tk.Tk()
root.title("Suma de Colas con Visualización")

colaA, colaB, colaR = Cola(), Cola(), Cola()

tk.Label(root, text="Agregar a Cola A:").grid(row=0, column=0, padx=10, pady=5)
entry_a = tk.Entry(root, width=10)
entry_a.grid(row=0, column=1, padx=10, pady=5)
tk.Button(root, text="Agregar", command=agregar_a).grid(row=0, column=2, padx=10, pady=5)

tk.Label(root, text="Agregar a Cola B:").grid(row=1, column=0, padx=10, pady=5)
entry_b = tk.Entry(root, width=10)
entry_b.grid(row=1, column=1, padx=10, pady=5)
tk.Button(root, text="Agregar", command=agregar_b).grid(row=1, column=2, padx=10, pady=5)

canvas_a = tk.Canvas(root, width=80, height=350, bg="lightgray")
canvas_a.grid(row=2, column=0, padx=10, pady=10)

canvas_b = tk.Canvas(root, width=80, height=350, bg="lightgray")
canvas_b.grid(row=2, column=1, padx=10, pady=10)

canvas_r = tk.Canvas(root, width=80, height=350, bg="lightgray")
canvas_r.grid(row=2, column=2, padx=10, pady=10)

root.mainloop()