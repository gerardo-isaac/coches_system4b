from models.coches_model import CochesModel


class CochesController:
    def __init__(self,vista):
        self.vista=vista

    def insertar_controller(self):
        coche1=CochesModel(self.vista._marca.get(),self.vista._color.get(),self.vista._modelo.get(),self.vista._velocidad.get(),self.vista._potencia.get(),self.vista._asientos.get())
        respuesta=coche1.insertar()
        self.vista.respuesta_sql(respuesta)
        if respuesta:
            self.vista.insertar_view()

    def eliminar_controller(self):
            id=self.vista.id.get().strip()
            resp=self.vista.confirmar_eliminacion("eliminar")
            if resp:
                respuesta=CochesModel.eliminar(id)
                self.vista.respuesta_sql(respuesta)
                if respuesta:
                    self.vista.eliminar_view()

    def consultar_controller(self,filas):
        registros= CochesModel.consultar()
        if len(registros)>0:
            num_coches=1
            for fila in registros:
                filas=filas+f"\n{num_coches:<20}{fila[0]:<20}{fila[1]:<20}{fila[2]:<20}{fila[3]:<20}{fila[4]:<20}{fila[5]:<20}{fila[6]:<20}"
                num_coches+=1
        else:
                print("\n\n\t ¡...No existen datos que mostrarpor el momento ...!")

        return filas


    def modificar_controller(self):
        id=self.vista.id.get().strip()
        coche1=CochesModel(self.vista._marca.get(),self.vista._color.get(),self.vista._modelo.get(),self.vista._velocidad.get(),self.vista._potencia.get(),self.vista._asientos.get())
        respuesta=coche1.actualizar(id)
        self.vista.respuesta_sql(respuesta)
        if respuesta:
            self.vista.modificar_view()

    def buscar_controller(self,tipo_accion):
        id=self.vista.id.get().strip()
        coche1=CochesModel.buscar(id) if id.isascii() and id.isdecimal() else []
        self.vista.mostrar_busqueda(coche1,tipo_accion)

    def obtener_coches(self):
        return CochesModel.consultar()