from tkinter import *
from tkinter import messagebox, StringVar, ttk
from controllers.coches_controller import CochesController


class CochesView:
    def __init__(self,ventana):
        self.controlador = CochesController(self)
        self.ventana=ventana
        self.ventana.title("Gestion de coches")
        self.ventana.geometry("800x600")
        self.ventana.resizable(0,0)
        self.main()

    def borrarPantalla(self):
        for widget in self.ventana.winfo_children():
            widget.destroy()

    def barraMenu(self):
        #Menu de Opciones
        menuBar = Menu(self.ventana)
        self.ventana.config(menu=menuBar)


        menuPrincipal = Menu(menuBar, tearoff=False)
        menuBar.add_cascade(label="Principal" , menu=menuPrincipal)
        menuPrincipal.add_command(label="Menu Principal",command=self.main)
        menuPrincipal.add_command(label="Menu Acciones",command=self.menu_acciones)
        menuPrincipal.add_separator()
        menuPrincipal.add_command(label="Salir",command=self.ventana.quit)

        accionesMenu = Menu(menuBar , tearoff=False)
        menuBar.add_cascade(label="Acciones" , menu=accionesMenu)
        accionesMenu.add_command(label="Agregar",command=self.insertar_view)
        accionesMenu.add_command(label="Borrar",command=self.eliminar_view)
        accionesMenu.add_command(label="Modificar",command=self.modificar_view)
        accionesMenu.add_command(label="Mostrar",command=self.consultar_view)
        accionesMenu.add_separator()
        accionesMenu.add_command(label="Regresar",command=self.main)

    #VISTAS DEL SISTEMA
    def menu_acciones(self):
        self.borrarPantalla()
        self.barraMenu()
        tipo="Coches"
        Label(self.ventana,text=f"\n...::: menu de {tipo} :::... \n").pack(pady=10)
        self.frame1=Frame(self.ventana)
        self.frame1.pack(pady=10)
        Button(self.frame1,text="Agregar",width=10,height=3,command=self.insertar_view).grid(row=0,column=0,pady=5,padx=5,sticky="e")
        Button(self.frame1,text="Borrar",width=10,height=3,command=self.eliminar_view).grid(row=0,column=1,pady=5,padx=5,sticky="e")
        Button(self.frame1,text="Modificar",width=10,height=3,command=self.modificar_view).grid(row=1,column=0,pady=5,padx=5,sticky="e")
        Button(self.frame1,text="Mostrar",width=10,height=3,command=self.consultar_view).grid(row=1,column=1,pady=5,padx=5,sticky="e")
        Button(self.frame1,text="Salir",width=10,height=3,command=self.main).grid(row=2,column=0,columnspan=2,pady=5,padx=5)

    def main (self):
        self.borrarPantalla()
        self.barraMenu()
        Label(self.ventana,text="\n...::: M E N U   P R I N C I P A L :::...").pack(pady=10)
        self.frame1=Frame(self.ventana)
        self.frame1.pack(pady=10)
        Button(self.frame1,text="1.- Coches",width=10,height=3,command=self.menu_acciones).grid(row=0,column=0,pady=5,padx=5,sticky="e")
        Button(self.frame1,text="2.- Salir",width=10,height=3,command=self.ventana.quit).grid(row=1,column=0,pady=5,padx=5,sticky="w")

    def insertar_view(self):
        self.borrarPantalla()
        self.barraMenu()
        Label(self.ventana,text="...Ingresar los datos de Coche").pack(pady=10)

        self.frame1=Frame(self.ventana)
        self.frame1.pack(pady=10)


        Label(self.frame1,text="Marca").grid(row=0,column=0,pady=5,padx=5,sticky="e")
        self._marca=Entry(self.frame1)
        self._marca.focus()
        self._marca.grid(row=0,column=1,pady=5,padx=5,sticky="w")

        Label(self.frame1,text="Color").grid(row=1,column=0,pady=5,padx=5,sticky="e")
        self._color=Entry(self.frame1)
        self._color.grid(row=1,column=1,pady=5,padx=5,sticky="w")

        Label(self.frame1,text="Modelo").grid(row=2,column=0,pady=5,padx=5,sticky="e")
        self._modelo=Entry(self.frame1)
        self._modelo.grid(row=2,column=1,pady=5,padx=5,sticky="w")

        Label(self.frame1,text="Velocidad").grid(row=3,column=0,pady=5,padx=5,sticky="e")
        self._velocidad=Entry(self.frame1)
        self._velocidad.grid(row=3,column=1,pady=5,padx=5,sticky="w")

        Label(self.frame1,text="Potencia").grid(row=4,column=0,pady=5,padx=5,sticky="e")
        self._potencia=Entry(self.frame1)
        self._potencia.grid(row=4,column=1,pady=5,padx=5,sticky="w")

        Label(self.frame1,text="Asientos").grid(row=5,column=0,pady=5,padx=5,sticky="e")
        self._asientos=Entry(self.frame1)
        self._asientos.grid(row=5,column=1,pady=5,padx=5,sticky="w")

        Button(self.frame1,text="Guardar",command=self.controlador.insertar_controller).grid(row=6,column=0,pady=10,padx=5,sticky="e")
        Button(self.frame1,text="Regresar",command=self.menu_acciones).grid(row=6,column=1,pady=10,padx=5,sticky="e")

    def eliminar_view(self):
        self.borrarPantalla()
        self.barraMenu()

        Label(self.ventana, text="...Ingresar el ID del Coche a eliminar...").pack(pady=10)

        self.frame1 = Frame(self.ventana)
        self.frame1.pack(pady=10)

        Label(self.frame1, text="ID").grid(row=0, column=0, padx=5, pady=5)
        self.var_id = StringVar()
        self.id = Entry(self.frame1, textvariable=self.var_id)
        self.id.grid(row=0, column=1, padx=5, pady=5)
        self.id.focus()

        self.btn_buscar = Button(
            self.frame1, text="Buscar",
            command=lambda: self.controlador.buscar_controller("eliminar")
        )
        self.btn_buscar.grid(row=1, column=0, columnspan=2, pady=10)

        self.frame2 = Frame(self.ventana)
        self.frame2.pack(pady=10)

        campos = ["Marca", "Color", "Modelo", "Velocidad", "Potencia", "Asientos"]
        self.datos_eliminar = []

        for fila, nombre in enumerate(campos):
            Label(self.frame2, text=nombre).grid(
                row=fila, column=0, padx=5, pady=5, sticky="e"
            )
            dato = StringVar()
            self.datos_eliminar.append(dato)
            Entry(self.frame2, textvariable=dato, state="readonly").grid(
                row=fila, column=1, padx=5, pady=5, sticky="w"
            )

        self.btn_eliminar = Button(
            self.ventana, text="Eliminar", state="disabled",
            command=self.controlador.eliminar_controller
        )
        self.btn_eliminar.pack(pady=10)
        Button(self.ventana, text="Regresar", command=self.menu_acciones).pack(pady=10)

        def limpiar_busqueda(*args):
            for dato in self.datos_eliminar:
                dato.set("")
            self.cambiar_estado_btn(False, "eliminar")

        self.var_id.trace_add("write", limpiar_busqueda)

    def modificar_view(self):
            self.borrarPantalla()
            self.barraMenu()
            Label(self.ventana,text="...Ingresar el ID del Coche a modificar...").pack(pady=10)

            self.frame1=Frame(self.ventana)
            self.frame1.pack(pady=10)


            Label(self.frame1,text="ID").grid(row=0,column=0,pady=5,padx=5,sticky="e")
            self.var_id=StringVar()
            self.id=Entry(self.frame1,textvariable=self.var_id)
            self.var_id.trace_add("write", lambda *_: self.cambiar_estado_btn(False,"modificar"))
            self.id.focus()
            self.id.grid(row=0,column=1,pady=5,padx=5,sticky="w")

            self.btn_buscar=Button(self.frame1,text="Buscar",command=lambda:self.controlador.buscar_controller("modificar"))
            self.btn_buscar.grid(row=1,column=0,pady=10,columnspan=2,padx=5)

            # Variables asociadas a los campos
            self.var_marca=StringVar()
            self.var_color=StringVar()
            self.var_modelo=StringVar()
            self.var_velocidad=StringVar()
            self.var_potencia=StringVar()
            self.var_asientos=StringVar()

            self.frame2=Frame(self.ventana)
            self.frame2.pack(pady=10)

            Label(self.frame2,text="Nueva Marca").grid(row=0,column=0,pady=5,padx=5,sticky="e")
            self._marca=Entry(self.frame2,textvariable=self.var_marca)
            self._marca.grid(row=0,column=1,pady=5,padx=5,sticky="w")

            Label(self.frame2,text="Nuevo Color").grid(row=1,column=0,pady=5,padx=5,sticky="e")
            self._color=Entry(self.frame2,textvariable=self.var_color)
            self._color.grid(row=1,column=1,pady=5,padx=5,sticky="w")

            Label(self.frame2,text="Nuevo Modelo").grid(row=2,column=0,pady=5,padx=5,sticky="e")
            self._modelo=Entry(self.frame2,textvariable=self.var_modelo)
            self._modelo.grid(row=2,column=1,pady=5,padx=5,sticky="w")

            Label(self.frame2,text="Nuevo Velocidad").grid(row=3,column=0,pady=5,padx=5,sticky="e")
            self._velocidad=Entry(self.frame2,textvariable=self.var_velocidad)
            self._velocidad.grid(row=3,column=1,pady=5,padx=5,sticky="w")

            Label(self.frame2,text="Nueva Potencia").grid(row=4,column=0,pady=5,padx=5,sticky="e")
            self._potencia=Entry(self.frame2,textvariable=self.var_potencia)
            self._potencia.grid(row=4,column=1,pady=5,padx=5,sticky="w")

            Label(self.frame2,text="Nuevos Asientos").grid(row=5,column=0,pady=5,padx=5,sticky="e")
            self._asientos=Entry(self.frame2,textvariable=self.var_asientos)
            self._asientos.grid(row=5,column=1,pady=5,padx=5,sticky="w")

            self.btn_modificar=Button(self.ventana,text="Guardar",state="disabled",command=self.controlador.modificar_controller)
            self.btn_modificar.pack(pady=10)

            Button(self.ventana,text="Regresar",command=self.menu_acciones).pack(pady=10)

    def consultar_view(self):
        self.borrarPantalla()
        self.barraMenu()
        Label(self.ventana,text="::: Consultar los coches :::").pack(pady=10)

        # Tabla
        columnas = ("ID", "Marca", "Color", "Modelo",
                    "Velocidad", "Potencia", "Asientos")
        anchos = (50, 145, 125, 85, 105, 100, 90)

        self.tree = ttk.Treeview(
            self.ventana, columns=columnas, show="headings"
        )

        for columna, ancho in zip(columnas, anchos):
            self.tree.heading(columna, text=columna, anchor="center")
            self.tree.column(columna, width=ancho, minwidth=45, anchor="center")

        self.tree.pack(fill="both", expand=False)

        #Colocar los datos en la tabla
        self.mostrar_coches()

        Button(self.ventana,text="Regresar",command=self.menu_acciones).pack(pady=5)

    def cambiar_estado_btn(self,estado,tipo_accion):
        if estado:
          if tipo_accion=="eliminar":
            self.btn_eliminar.config(state="normal")
          elif tipo_accion=="modificar":
            self.btn_modificar.config(state="normal")

        else:
            if tipo_accion=="eliminar":
                self.btn_eliminar.config(state="disabled")
            elif tipo_accion=="modificar":
                self.btn_modificar.config(state="disabled")

    def confirmar_eliminacion(self,tipo):
        resp=messagebox.askokcancel(title="...¡Atencion!...",message=f"...¿Deseas {tipo} este registro?...")
        return resp

    def respuesta_sql(self,respuesta):
        if respuesta:
            messagebox.showinfo(title="... Exitoso ...",message="... ¡Accion Realizada con Exito!")
        else:
            messagebox.showerror(title="...¡ Verifique por favo !...",message="...¡Esta Accion no pudo realizarse en este momento!...")

    def mostrar_coches(self):
        for row in self.tree.get_children():
            self.tree.delete(row)
        for row in self.controlador.obtener_coches():
            self.tree.insert("", "end", values=row)

    def mostrar_busqueda(self,coche1,tipo_accion):
        if len(coche1)>0:
            if tipo_accion == "eliminar":
                coche = coche1[0]

                for fila in range(6):
                    self.datos_eliminar[fila].set(coche[fila + 1])

                messagebox.showinfo("Registro encontrado", "Se encontró el coche.")
            else:
                messagebox.showinfo(
                    title="Registro encontrado",
                    message="El registro fue encontrado, puedes modificarlo."
                )
            self.cambiar_estado_btn(True,tipo_accion)
            if tipo_accion=="modificar":
                self.var_marca.set(coche1[0][1])
                self.var_color.set(coche1[0][2])
                self.var_modelo.set(coche1[0][3])
                self.var_velocidad.set(coche1[0][4])
                self.var_potencia.set(coche1[0][5])
                self.var_asientos.set(coche1[0][6])

        else:
            messagebox.showerror(title="...¡ verifique por favor !...",message=f"...¡El registro no fue encontrado, no es posible {tipo_accion}!...")
            self.cambiar_estado_btn(False,tipo_accion)