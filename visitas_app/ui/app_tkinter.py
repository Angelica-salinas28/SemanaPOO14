import tkinter as tk
from tkinter import ttk, messagebox

class AppTkinter:
    def __init__(self, root, servicio):
        self.root = root
        self.servicio = servicio

        self.root.title("Registro de Visitantes")
        self.root.geometry("600x400")

        # ===== FORMULARIO =====
        tk.Label(root, text="Cédula").pack()
        self.entry_cedula = tk.Entry(root)
        self.entry_cedula.pack()

        tk.Label(root, text="Nombre").pack()
        self.entry_nombre = tk.Entry(root)
        self.entry_nombre.pack()

        tk.Label(root, text="Motivo").pack()
        self.entry_motivo = tk.Entry(root)
        self.entry_motivo.pack()

        # ===== BOTONES =====
        tk.Button(root, text="Registrar", command=self.registrar).pack(pady=5)
        tk.Button(root, text="Eliminar", command=self.eliminar).pack(pady=5)
        tk.Button(root, text="Limpiar", command=self.limpiar).pack(pady=5)

        # ===== TABLA =====
        self.tree = ttk.Treeview(root, columns=("Cedula", "Nombre", "Motivo"), show="headings")
        self.tree.heading("Cedula", text="Cédula")
        self.tree.heading("Nombre", text="Nombre")
        self.tree.heading("Motivo", text="Motivo")
        self.tree.pack(fill="both", expand=True)

    def registrar(self):
        cedula = self.entry_cedula.get()
        nombre = self.entry_nombre.get()
        motivo = self.entry_motivo.get()

        if self.servicio.registrar_visitante(cedula, nombre, motivo):
            messagebox.showinfo("Éxito", "Visitante registrado")
            self.actualizar_tabla()
            self.limpiar()
        else:
            messagebox.showerror("Error", "Datos inválidos o cédula repetida")

    def eliminar(self):
        seleccionado = self.tree.selection()
        if not seleccionado:
            messagebox.showwarning("Atención", "Seleccione un registro")
            return

        cedula = self.tree.item(seleccionado[0])['values'][0]

        if self.servicio.eliminar_visitante(cedula):
            messagebox.showinfo("Éxito", "Visitante eliminado")
            self.actualizar_tabla()
        else:
            messagebox.showerror("Error", "No se pudo eliminar")

    def limpiar(self):
        self.entry_cedula.delete(0, tk.END)
        self.entry_nombre.delete(0, tk.END)
        self.entry_motivo.delete(0, tk.END)

    def actualizar_tabla(self):
        for fila in self.tree.get_children():
            self.tree.delete(fila)

        for v in self.servicio.obtener_visitantes():
            self.tree.insert("", "end", values=(v.cedula, v.nombre, v.motivo))