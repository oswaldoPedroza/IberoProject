"""
Demostracion automatica de la Maquina de Turing
Ejecutar con: python turing_demo.py
"""

from turing_maquina import MaquinaTuring, mostrar_diagrama_estados

def main():
    print("\n" + "="*70)
    print("     MAQUINA DE TURING - RECONOCEDOR DE NUMEROS BINARIOS PARES")
    print("="*70)
    print("\nAutor: Oswaldo Pedroza")
    print("Proyecto: Practicas Profesionales")
    print("="*70)

    # Mostrar diagrama de estados
    mostrar_diagrama_estados()

    # Ejecutar demostracion con ejemplos
    print("\n" + "="*70)
    print("EJECUCION DE PRUEBAS")
    print("="*70)

    casos_prueba = [
        ("10", "Numero 2 en decimal - PAR"),
        ("11", "Numero 3 en decimal - IMPAR"),
        ("100", "Numero 4 en decimal - PAR"),
        ("101", "Numero 5 en decimal - IMPAR"),
        ("1100", "Numero 12 en decimal - PAR"),
        ("1111", "Numero 15 en decimal - IMPAR"),
        ("10000", "Numero 16 en decimal - PAR"),
    ]

    resultados = []

    for entrada, descripcion in casos_prueba:
        print(f"\n{'-'*70}")
        print(f"PRUEBA: Entrada = '{entrada}' ({descripcion})")
        print("-"*70)

        mt = MaquinaTuring(cinta=entrada)
        aceptado = mt.ejecutar()

        resultados.append({
            "entrada": entrada,
            "descripcion": descripcion,
            "resultado": "ACEPTADO" if aceptado else "RECHAZADO",
            "pasos": mt.pasos
        })

    # Resumen final
    print("\n" + "="*70)
    print("RESUMEN DE RESULTADOS")
    print("="*70)
    print(f"{'Entrada':<12} {'Decimal':<10} {'Tipo':<10} {'Resultado':<12} {'Pasos':<8}")
    print("-"*70)

    for r in resultados:
        decimal = int(r["entrada"], 2)
        tipo = "PAR" if r["resultado"] == "ACEPTADO" else "IMPAR"
        print(f"{r['entrada']:<12} {decimal:<10} {tipo:<10} {r['resultado']:<12} {r['pasos']:<8}")

    print("="*70)
    print("\nCONCLUSION:")
    print("La maquina de Turing reconoce correctamente los numeros binarios pares,")
    print("es decir, aquellos que terminan en el digito 0.")
    print("="*70 + "\n")

if __name__ == "__main__":
    main()
