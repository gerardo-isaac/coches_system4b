from conexionBD import cursor,conexion

class docente:
  def __init__(self,nombre,apellidos,especialidad):
    self._nombre=nombre
    self._apellidos=apellidos
    self.especialidad=especialidad
   
  @property  
  def nombre(self):
     return self._nombre 

  @property 
  def apellidos(self):
    return self._apellidos

  @property 
  def especialidad(self):
       return self._especialidad 



  @nombre.setter
  def nombre(self,nombre):
       self._nombre=nombre
   
  @especialidad.setter
  def nota(self,nota):
       self._nota=nota

  @apellidos.setter
  def nota(self,nota):
       self._nota=nota


  def insertar(self):
     try:
        cursor.execute("insert into estudiantes values (null,%s,%s,s%)",(self._nombre,self._apellidos,self._especialidad))
        conexion.commit()
        return True
     except:
        return False    
      
  @staticmethod
  def consultar():
    try:
      cursor.execute("select * from docente")
      return cursor.fetchall()
    except:
      return []
      
  @staticmethod
  def eliminar(id):
    try:
        cursor.execute("delete from docente where id=%s",(id,))
        conexion.commit()
        return True
    except:
        return False
      
  def actualizar(self,id):
    try:
        cursor.execute("update estudiantes set nombre=%s,nota=%s where id=%s",(self._nombre,self._nota,id))
        conexion.commit()
        return True
    except:
        return False