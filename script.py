def somar(a, b):  # Função para somar
    return a + b


import unittest


class TestSomar(unittest.TestCase):
    def setUp(self):
        print("\nPreparando o teste de soma")

    def tearDown(self):
        print("Finalizando o teste de soma")

    def test_somar(self):
        self.assertEqual(somar(1, 3), 6, "1 + 3 é igual a 4!")  # Teste da função somar

if __name__ == '__main__':
    unittest.main()