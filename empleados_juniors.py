"""tomado de ejemplo de soy dalto oop phyton youtube

Pongo mi marca personal y busco crear una lista de empleados

para diferenciar a los nuevos (que nec entrenamiento) -"juniors"

de los que ya poseen experiencias "semi"

y "senior" que ya son con amplios nivel de experiencia

basicamente el programa busca clasificarlos para saber

cuando deben ser capacitados y cuando no

"""




 class Personal:
    def __init__(self,nombre,edad,nacionalidad,antiguedad):
        self._nombre = nombre
        self._edad = edad
        self._antiguedad
        
 """el get obtiene el valor"""       
        
    def get_nombre(self):
        return self._nombre
    
    def get_edad(self):
        return self._edad
    
    def get_nacionalidad(self):
        return self._nacionalidad
    
    def get_antiguedad(self):
        return self._antiguedad
 
 
    
"""el super es para tomar las anteriores caracteristicas y agregarle mas"""
        
 
 
 
 
 class Empleado(Personal):
     def __init__(self, nombre, edad, nacionalidad, antiguedad, trabajo,salario):
       super().__init__(nombre,edad,nacionalidad)
       self._trabajo = trabajo
       self._salario = salario
 
 
  """el get obtiene el valor"""       
        
    def get_trabajo(self):
        return self._trabajo
    
    def get_salario(self):
        return self._salario
     
        
  #SETTER
    """el set cambia y modifica"""
    
    def set_nombre(self, nuevo nombre):
        self._nombre= nuevo_nombre
        
        
    def set_edad(self, edad):
        self._edad= nueva_edad
        
    def set_nacionalidad(self, nueva_nacionalidad):
        self._nacionalidad= nueva_nacionalidad
        
    def set_antiguedad(self, nueva_antiguedad):
        self._antiguedad= nuevo_antiguedad
        
    #COMPORTAMIENTOS 
   
   
   class Empresa:
    def __init__(self, nombre_empresa):
        self._nombre_empresa= nombre_empresa
        self._nombre= []
        
    def junior_o_no:
        
        if antiguedad <1:
        print('Empleado nuevo necesita... ser capacitado por Semi o Senior')
        
        elif antiguedad >1 and <10:
        print(f'Bienvido empleado Semi...' {nombre})
        
        else:
        print(f'Bienvenido empleado Senior '{nombre}... 'esperamos la capacitacion de los juniors')
 
    def cubrir_vacaciones:
        
        try:
        if antiguedad>1:
            print(f'hola empleado {self.nombre}'
            print(f'Cubrir vacaciones... Ir a RRHH para pedir entre ENERO/FER/ o MARZO')
        
        exept:
            print('error de empleado... debe tener antiguedad')
        
        
        
    def listar_empleados(self):
       print(f'Empleado {self.nombre}, edad {self.edad}.. es: {junior_o_no}')
       print(f'{antiguedad}')       
       
         
    def sumar_juniors(self):
       
       
  def mostrar_menu():
    print('1.agregar Empleado')
    print('2.listar empleados')
    print('3.mostrar detalle empleado')
    print('4.mostrar todos los empleados')
    print('5.mostrar vacaciones a cubrir')
    print('6.SALIR')
                  
  #creamos la lista
                    
   
                  
                  
                  
                  
                  
                  
                  
                  
                  
                  
                  
                  
                  
    
       
       
       
       
       
       
       
       
       
       
       
       


        
        
        
        
        
        
        
        
        
        
        
        