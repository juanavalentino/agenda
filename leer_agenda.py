'''
leer_agenda (agenda:txt): list[str] {
requiere = {True}
asegura = {Dado un txt con la lista de contactos devolver una lista con todos los que esten registrados}
}
'''


def leer_agenda (nombre_archivo):
    contactos:list[str] = []
    with open(nombre_archivo,'r') as agenda:
        for contacto in agenda:
            contactos.append(contacto.strip())
    return contactos

if __name__ == "__main__":
    resultado = leer_agenda('agenda.txt')

    print(f'Acá tenes tu lista de contactos: \n')
    for persona in resultado:
        print(f'• {persona}')