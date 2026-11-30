"""Tarea programada 2 - CI-0116. Menú principal."""
import asignacion
import distribucion
import vendedor



def main():
    
    while True:
        print("\n=== MENÚ ===\n1. Asignación 1 a 1\n2. Distribucion de un recurso\n3. Mochila\n4. Vendedor\n0. Salir")
        opcion = input("Problema: ").strip()
        if opcion == "1":
            asignacion.resolver()
        elif opcion == "2":
            distribucion.resolver()
        elif opcion == "3":
            print("\nEn proceso de implementacion")
        elif opcion == "4":
            vendedor.resolver()
        elif opcion == "0":
            break
        else:
            print("\nOpción inválida.")

if __name__ == "__main__":
    main()
