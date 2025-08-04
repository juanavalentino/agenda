def leer_agenda(nombre_archivo):
    try:
        with open(nombre_archivo, 'r') as archivo:
            return [linea.strip() for linea in archivo]
    except FileNotFoundError:
        return []

def agregar_contacto(nombre_archivo, contacto):
    with open(nombre_archivo, 'a+') as archivo:
        archivo.seek(0)
        contenido = archivo.read()
        if contenido and not contenido.endswith('\n'):
            archivo.write('\n')
        archivo.write(contacto + '\n')

def mostrar_menu():
    print("\n🗂️  AGENDA DE CONTACTOS")
    print("1. Ver contactos")
    print("2. Agregar contacto")
    print("3. Salir")

def main():
    archivo = 'agenda.txt'
    while True:
        mostrar_menu()
        opcion = input("Elegí una opción: ")

        if opcion == '1':
            contactos = leer_agenda(archivo)
            if contactos:
                print("\n📇 Tus contactos:")
                for persona in contactos:
                    print(f"• {persona}")
            else:
                print("⚠️ La agenda está vacía.")
        elif opcion == '2':
            contacto = input("Ingresá el nuevo contacto: ")
            agregar_contacto(archivo, contacto)
            print("✅ Contacto agregado con éxito.")
        elif opcion == '3':
            print("👋 ¡Hasta luego!")
            break
        else:
            print("❌ Opción inválida. Intentá de nuevo.")

if __name__ == "__main__":
    main()
