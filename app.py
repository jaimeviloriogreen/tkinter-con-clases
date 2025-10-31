import tkinter as tk

class MyTkinterApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("My tkinter app")
        self.geometry("500x500")
        self.resizable(width=0, height=0)

        self.create_widgets()

    def create_widgets(self):
        self.label = tk.Label(self, text="Hola Mundo")
        self.label.pack()

        self.close_button = tk.Button(
            self, text="Cerrar app", command=self.destroy)
        self.close_button.pack()

        self.input = tk.Entry(self)
        self.input.pack()

        self.input_button = tk.Button(
            self, text="Captura nombre", command=self.get_name)
        self.input_button.pack()

    def get_name(self):
        self.my_label = tk.Label()
        my_name = self.input.get()

        label = tk.Label(self, text=my_name)
        label.pack()


if __name__ == "__main__":
    app = MyTkinterApp()
    # Aquí se ejecuta
    app.mainloop()
