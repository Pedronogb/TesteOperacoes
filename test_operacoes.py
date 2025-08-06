def somar(a, b):            # Função para somar
    return a + b 
    
def subtrair(a, b):         # Função para diminuir
    return a - b

def multiplicar(a, b):      # Função para multiplicar
    return a * b

def dividir(a , b):         # Função para dividir
    return a / b

import unittest

class TestSomar(unittest.TestCase):
    def test_somar(self):
        self.assertEqual(somar(1, 3), 4)            # Teste da função somar

class TestSubtrair(unittest.TestCase):
    def test_subtrair(self):
        self.assertEqual(subtrair(3, 1), 2)         # Teste da função diminuir
    
class TestMultiplicar(unittest.TestCase):
    def test_multiplicar(self):
        self.assertEqual(multiplicar(3, 2), 6)      # Teste da função multiplicar

class TestDividir(unittest.TestCase):
    def test_dividir(self):
        self.assertEqual(dividir(8, 2), 4)          # Teste da função dividir

if __name__ == '__main__':
    unittest.main()