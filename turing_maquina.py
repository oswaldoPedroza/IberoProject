"""
Máquina de Turing que reconoce números binarios pares
Un número binario es par si termina en 0
"""

class MaquinaTuring:
    def __init__(self, cinta="", estado_inicial="q0", estado_final="q_accept"):
        self.cinta = list(cinta) if cinta else ["_"]
        self.estado = estado_inicial
        self.estado_final = estado_final
        self.posicion = 0
        self.pasos = 0
        self.historial = []

        # Tabla de transiciones: (estado, simbolo_leido) -> (nuevo_estado, simbolo_escrito, direccion)
        # L = izquierda, R = derecha, S = sin movimiento
        self.transiciones = {
            # Estado q0: mover hacia la derecha hasta encontrar el final
            ("q0", "0"): ("q0", "0", "R"),
            ("q0", "1"): ("q0", "1", "R"),
            ("q0", "_"): ("q1", "_", "L"),  # Fin de la cinta, regresar

            # Estado q1: verificar último dígito
            ("q1", "0"): ("q_accept", "0", "S"),  # Termina en 0 -> PAR
            ("q1", "1"): ("q_reject", "1", "S"),  # Termina en 1 -> IMPAR
        }

    def obtener_simbolo(self):
        """Obtiene el símbolo en la posición actual"""
        if 0 <= self.posicion < len(self.cinta):
            return self.cinta[self.posicion]
        return "_"

    def escribir_simbolo(self, simbolo):
        """Escribe un símbolo en la posición actual"""
        if 0 <= self.posicion < len(self.cinta):
            self.cinta[self.posicion] = simbolo
        elif simbolo != "_":
            # Extender la cinta si es necesario
            if self.posicion >= len(self.cinta):
                self.cinta.extend(["_"] * (self.posicion - len(self.cinta) + 1))
            self.cinta[self.posicion] = simbolo

    def mover(self, direccion):
        """Mueve el cabezal en la dirección especificada"""
        if direccion == "L":
            self.posicion = max(0, self.posicion - 1)
        elif direccion == "R":
            self.posicion += 1
            # Extender cinta si llegamos al final
            if self.posicion >= len(self.cinta):
                self.cinta.append("_")
        # "S" significa sin movimiento

    def paso(self):
        """Ejecuta un paso de la máquina de Turing"""
        simbolo = self.obtener_simbolo()
        clave = (self.estado, simbolo)

        # Guardar estado antes del paso
        self.historial.append({
            "paso": self.pasos,
            "estado": self.estado,
            "cinta": "".join(self.cinta),
            "posicion": self.posicion,
            "simbolo": simbolo
        })

        if clave in self.transiciones:
            nuevo_estado, nuevo_simbolo, direccion = self.transiciones[clave]
            self.escribir_simbolo(nuevo_simbolo)
            self.estado = nuevo_estado
            self.mover(direccion)
            self.pasos += 1
            return True
        else:
            # No hay transición definida - estado de rechazo
            self.estado = "q_reject"
            return False

    def ejecutar(self, max_pasos=1000):
        """Ejecuta la máquina hasta llegar a un estado final o máximo de pasos"""
        print(f"\n{'='*60}")
        print(f"MÁQUINA DE TURING - Reconocedor de Binarios Pares")
        print(f"{'='*60}")
        print(f"Cinta inicial: {''.join(self.cinta)}")
        print(f"Estado inicial: {self.estado}")
        print(f"{'='*60}\n")

        while self.estado not in ["q_accept", "q_reject"] and self.pasos < max_pasos:
            self.paso()
            self.mostrar_estado()

        self.mostrar_resultado()
        return self.estado == "q_accept"

    def mostrar_estado(self):
        """Muestra el estado actual de la máquina"""
        cinta_vis = "".join(self.cinta)
        indicador = " " * self.posicion + "^"
        print(f"Paso {self.pasos:3d} | Estado: {self.estado:10s} | Cinta: {cinta_vis} | Pos: {self.posicion}")
        print(f"         {' ' * 27}{indicador}")

    def mostrar_resultado(self):
        """Muestra el resultado final"""
        print(f"\n{'='*60}")
        if self.estado == "q_accept":
            print("RESULTADO: ACEPTADO [OK]")
            print(f"El numero binario {''.join(self.cinta).strip('_')} es PAR (termina en 0)")
        else:
            print("RESULTADO: RECHAZADO [X]")
            print(f"El numero binario {''.join(self.cinta).strip('_')} es IMPAR (termina en 1)")
        print(f"Pasos ejecutados: {self.pasos}")
        print(f"{'='*60}\n")


def mostrar_diagrama_estados():
    """Muestra el diagrama de estados de la máquina"""
    print("\n" + "="*60)
    print("DIAGRAMA DE ESTADOS")
    print("="*60)
    print("""
    TABLA DE TRANSICIONES (funcion delta):

    Estado q0 (busqueda):
    +-----------------------------------------+
    |  q0, 0 -> q0, 0, R  (mover derecha)     |
    |  q0, 1 -> q0, 1, R  (mover derecha)     |
    |  q0, _ -> q1, _, L  (fin de cinta)      |
    +-----------------------------------------+
                    |
                    v
    Estado q1 (verificacion):
    +-----------------------------------------+
    |  q1, 0 -> q_accept, 0, S  (ES PAR)      |
    |  q1, 1 -> q_reject, 1, S  (ES IMPAR)    |
    +-----------------------------------------+

    Representacion grafica:

         0/R, 1/R
        +--------+
        |        v
    -> (q0) -----> (q1) ----0/S----> ((q_accept))
        |          |
        |          +----1/S----> ((q_reject))
        |
        +-- _/L --+

    Leyenda:
    ->  : estado inicial
    (( )) : estado final (aceptacion/rechazo)
    R = Derecha, L = Izquierda, S = Sin movimiento
    """)
    print("="*60)


def main():
    print("\n" + "="*60)
    print("       MAQUINA DE TURING - BINARIOS PARES")
    print("="*60)

    while True:
        print("\nOpciones:")
        print("1. Probar numero binario")
        print("2. Ver diagrama de estados")
        print("3. Ejecutar demostracion automatica")
        print("4. Salir")

        opcion = input("\nSeleccione una opcion (1-4): ").strip()

        if opcion == "1":
            entrada = input("\nIngrese un numero binario (ej: 1010): ").strip()
            if not all(c in "01" for c in entrada):
                print("ERROR: La entrada debe contener solo 0s y 1s")
                continue

            mt = MaquinaTuring(cinta=entrada)
            mt.ejecutar()

        elif opcion == "2":
            mostrar_diagrama_estados()

        elif opcion == "3":
            print("\n" + "="*60)
            print("DEMOSTRACION AUTOMATICA")
            print("="*60)

            ejemplos = ["10", "11", "100", "101", "1100", "1111", "10000"]

            for ejemplo in ejemplos:
                print(f"\n>>> Probando: {ejemplo}")
                mt = MaquinaTuring(cinta=ejemplo)
                mt.ejecutar()

        elif opcion == "4":
            print("\nGracias por usar la Maquina de Turing!")
            print("Desarrollado para el proyecto de Practicas")
            break

        else:
            print("Opcion no valida. Intente de nuevo.")


if __name__ == "__main__":
    main()
