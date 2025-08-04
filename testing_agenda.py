import unittest
from agregar_contacto import *
from leer_agenda import *


class Test_leer_agenda (unittest.TestCase):
    def test_contacto_vacio (self):
        m = ['']
        self.assertEqual(leer_agenda('agenda_vacia.txt'),m)
    
class Test_agregar_contacto (unittest.TestCase):
    def test_desde_agenda_vacia (self):
        contacto = 'Juana'
        m = ['Juana']
        contactos = agregar_contacto('agenda_no_vacia.txt',contacto)
        self.assertEqual(contactos,m)



if __name__ == "__main__":
    unittest.main()