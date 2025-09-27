import tkinter as tk
from tkinter import messagebox


class ListaTareasApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Lista de Tareas")
        self.root.geometry("300x300")

        # ====== Campo de entrada para nuevas tareas ======
        self.entry_tarea = tk.Entry(self.root, width=40)
        self.entry_tarea.pack(pady=10)
        self.entry_tarea.bind("<Return>", self.agregar_tarea)  # Permite Enter para añadir

        # ====== Botones ======
        frame_botones = tk.Frame(self.root)
        frame_botones.pack(pady=5)

        btn_agregar = tk.Button(frame_botones, text="Añadir Tarea", command=self.agregar_tarea)
        btn_agregar.grid(row=0, column=0, padx=5)

        btn_completar = tk.Button(frame_botones, text="Marcar como Completada", command=self.marcar_completada)
        btn_completar.grid(row=0, column=1, padx=5)

        btn_eliminar = tk.Button(frame_botones, text="Eliminar Tarea", command=self.eliminar_tarea)
        btn_eliminar.grid(row=0, column=2, padx=5)

        # ====== Lista de tareas ======
        self.listbox_tareas = tk.Listbox(self.root, width=50, height=15, selectmode=tk.SINGLE)
        self.listbox_tareas.pack(pady=10)

        # Evento opcional: doble clic para marcar completada
        self.listbox_tareas.bind("<Double-1>", self.marcar_completada)

        # Lista interna para controlar tareas
        self.tareas = []

    def agregar_tarea(self, event=None):
        """Añadir una nueva tarea a la lista."""
        tarea = self.entry_tarea.get().strip()
        if tarea == "":
            messagebox.showwarning("Advertencia", "No puedes añadir una tarea vacía.")
            return
        self.listbox_tareas.insert(tk.END, tarea)
        self.tareas.append({"texto": tarea, "completada": False})
        self.entry_tarea.delete(0, tk.END)

    def marcar_completada(self, event=None):
        """Marcar una tarea como completada (tachada visualmente)."""
        seleccion = self.listbox_tareas.curselection()
        if not seleccion:
            messagebox.showinfo("Info", "Selecciona una tarea para marcarla.")
            return

        index = seleccion[0]
        tarea = self.tareas[index]

        if not tarea["completada"]:
            # Marcar como completada
            self.listbox_tareas.delete(index)
            self.listbox_tareas.insert(index, f"✔ {tarea['texto']}")
            self.listbox_tareas.itemconfig(index, fg="gray")
            tarea["completada"] = True
        else:
            # Desmarcar si ya estaba completada
            self.listbox_tareas.delete(index)
            self.listbox_tareas.insert(index, tarea["texto"])
            self.listbox_tareas.itemconfig(index, fg="black")
            tarea["completada"] = False

    def eliminar_tarea(self):
        """Eliminar una tarea seleccionada."""
        seleccion = self.listbox_tareas.curselection()
        if not seleccion:
            messagebox.showinfo("Info", "Selecciona una tarea para eliminarla.")
            return

        index = seleccion[0]
        self.listbox_tareas.delete(index)
        del self.tareas[index]


# ====== Programa principal ======
if __name__ == "__main__":
    root = tk.Tk()
    app = ListaTareasApp(root)
    root.mainloop()
       