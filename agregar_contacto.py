'''
agregar_contacto (agenda: txt): {
requiere = {Existe un txt llamado agenda}
asegura = {Agrega a la lista de contactos los contactos solicitados}
}
'''

def agregar_contacto(nombre_archivo, contacto):
    with open(nombre_archivo,'a') as agenda:
        agenda.write(contacto + '\n')
    contactos:list[str] = []
    with open(nombre_archivo,'r') as agenda:
        for contacto in agenda:
            contactos.append(contacto.strip())
    return contactos

if __name__ == "__main__":
    contacto = input('Escriba el contacto que quiere agregar:')
    resultado = agregar_contacto('agenda.txt',contacto)

    print(f'Así quedó su lista de contactos ahora:\n')
    for persona in resultado:
        print(f'• {persona.strip()}')