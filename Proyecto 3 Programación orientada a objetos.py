from abc import ABC, abstractmethod
class Empleado(ABC):

    _next_id = 1001

    def __init__(self, nombre: str, salario_base: float):
        self.__nombre = nombre
        self.__id_empleado = Empleado._next_id
        Empleado._next_id += 1
        self.__salario_base = salario_base
        self._proyectos_asignados = []
    @property
    def nombre(self) -> str: return self.__nombre
    @property
    def salario_base(self) -> float: return self.__salario_base
    @property
    def id_empleado(self) -> int: return self.__id_empleado
    @property
    def proyectos_asignados(self) -> list: return self._proyectos_asignados
    @abstractmethod
    def calcular_salario(self) -> float:
        pass
    def _asignar_proyecto_interno(self, proyecto):
        if proyecto not in self._proyectos_asignados:
            self._proyectos_asignados.append(proyecto)
    def mostrar_informacion(self):
        print(f"Tipo: {self.__class__.__name__}, Nombre: {self.nombre}, ID: {self.id_empleado}")
class Desarrollador(Empleado):
    NIVELES_BONO = {"Junior": 200.00, "SemiSenior": 500.00, "Senior": 1000.00}
    MAX_PROYECTOS = 3
    def __init__(self, nombre: str, salario_base: float, lenguajes: list, nivel: str):
        super().__init__(nombre, salario_base)
        self.lenguajes = lenguajes
        self.nivel = nivel if nivel in self.NIVELES_BONO else "Junior"
    def calcular_salario(self) -> float:
        bono = self.NIVELES_BONO.get(self.nivel, 0.00)
        return self.salario_base + bono
class Diseñador(Empleado):
    MAX_PROYECTOS = 2
    def __init__(self, nombre: str, salario_base: float, herramientas: list, especialidad: str):
        super().__init__(nombre, salario_base)
        self.herramientas = herramientas
        self.especialidad = especialidad
    def _calcular_bono_herramientas(self) -> float:
        bono = 0.0
        h_lower = [h.lower() for h in self.herramientas]
        if len(self.herramientas) >= 3: bono += 400.00
        if 'figma' in h_lower: bono += 300.00
        if len(self.herramientas) == 1 and ('photoshop' in h_lower or 'illustrator' in h_lower) and bono == 0.0:
            bono += 200.00
        return bono
    def calcular_salario(self) -> float:
        return self.salario_base + self._calcular_bono_herramientas()
class Gerente(Empleado):
    def __init__(self, nombre: str, salario_base: float, departamento: str):
        super().__init__(nombre, salario_base)
        self.departamento = departamento
        self.equipo = []
    def calcular_salario(self) -> float:
        total_salarios = sum(empleado.calcular_salario() for empleado in self.equipo)
        return self.salario_base + (total_salarios * 0.15)
    def agregar_al_equipo(self, empleado):
        if isinstance(empleado, (Desarrollador, Diseñador)) and empleado not in self.equipo:
            self.equipo.append(empleado)
class Proyecto:
    def __init__(self, nombre: str, presupuesto: float):
        self.nombre = nombre
        self.presupuesto = presupuesto
        self.empleados = [] 
    def agregar_empleado(self, empleado):
        if empleado in self.empleados:
            print(f" Error: {empleado.nombre} ya está asignado al proyecto '{self.nombre}'.")
            return
        if isinstance(empleado, Gerente):
            print(f" Error: El **Gerente** {empleado.nombre} no puede ser asignado como miembro a '{self.nombre}'.")
            return
        limite = float('inf')
        if isinstance(empleado, Desarrollador): limite = Desarrollador.MAX_PROYECTOS
        elif isinstance(empleado, Diseñador): limite = Diseñador.MAX_PROYECTOS
        if len(empleado.proyectos_asignados) >= limite:
            print(f" Error: {empleado.nombre} excede su límite de {limite} proyectos simultáneos.")
            return
        self.empleados.append(empleado)
        empleado._asignar_proyecto_interno(self) 
        print(f"✅ Empleado {empleado.nombre} asignado con éxito al proyecto '{self.nombre}'.")
    def costo_total(self) -> float:
        costo = sum(empleado.calcular_salario() for empleado in self.empleados)
        return costo
    def viabilidad(self) -> bool:
        return self.costo_total() <= self.presupuesto * 0.7
    def mostrar_informacion(self):
        costo = self.costo_total()
        viabilidad_status = "VIABLE" if self.viabilidad() else "NO VIABLE"
        print(f"\n--- Proyecto: {self.nombre} ---")
        print(f"Presupuesto: ${self.presupuesto:,.2f} | Costo: ${costo:,.2f} | Estado: {viabilidad_status}")
def procesar_empleados(lista_empleados: list):
    print("\n" + "=" * 50)
    print(" REPORTE DE GESTIÓN DE PERSONAL")
    print("=" * 50)
    for empleado in lista_empleados:
        tipo = empleado.__class__.__name__
        salario = empleado.calcular_salario()
        proyectos = len(empleado.proyectos_asignados)
        print(f"\n**{empleado.nombre}** (ID: {empleado.id_empleado}, Tipo: {tipo})")
        print(f"  - Salario Total Calculado: **${salario:,.2f}**")
        print(f"  - Proyectos Asignados: **{proyectos}**")
        if isinstance(empleado, Gerente):
            print(f"  - Rol Especial: Gerente del departamento de {empleado.departamento}.")
            print(f"  - Restricción: No puede ser asignado a proyectos como miembro.") # Requisito 4.4
        if isinstance(empleado, Desarrollador):
            print(f"  - Nivel: {empleado.nivel} | Lenguajes: {', '.join(empleado.lenguajes)}")
            print(f"  - Límite de Proyectos: {Desarrollador.MAX_PROYECTOS}")
        elif isinstance(empleado, Diseñador):
            print(f"  - Especialidad: {empleado.especialidad} | Herramientas: {', '.join(empleado.herramientas)}")
            if __name__ == "__main__":
                print(" Creando Empleados...")