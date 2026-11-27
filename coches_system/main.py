from tkinter import Tk
from views.conches_view import CochesView


if __name__ == "__main__":
    ventana=Tk()
    app=CochesView(ventana)
    ventana.mainloop()