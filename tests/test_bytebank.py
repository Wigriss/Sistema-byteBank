from codigo.bytebank import Funcionario
import pytest
from pytest import mark

class TestClass:
    def test_quando_idade_recebe_13_05_2000_deve_retornar_25(self):
        entrada = '13/05/2000'
        esperado = 25  #Given - contexto

        funcionario_teste = Funcionario('Teste', entrada, 1111)
        #When - ação
        resultado = funcionario_teste.idade()

        assert resultado == esperado # Then - desfecho

    def test_quando_sobrenome_recebe_Iara_Amorim_deve_retornar_Amorim(self):
        entrada = 'Iara Amorim' #Given
        esperado = 'Amorim'

        iara = Funcionario(entrada, '06/08/2005', 1800)
        resultado = iara.sobrenome() #When

        assert resultado == esperado

    def test_quando_decrescimo_salario_recebe_100000_deve_retornar_90000(self):
        entrada_salario = 100000 #Given
        entrada_nome = 'Paulo Alves'
        esperado = 90000

        funcionario_teste = Funcionario(entrada_nome, '11/11/2000', entrada_salario)
        funcionario_teste.decrescimo_salario() #When
        resultado = funcionario_teste.salario

        assert resultado == esperado

    @mark.calcular_bonus
    def test_quando_calcular_bonus_recebe_1000_deve_retornar_100(self):
        entrada = '1000'
        esperado = 100

        funcionario_teste = Funcionario('Teste', '11/12/2003', 1000)
        resultado = funcionario_teste.calcular_bonus()

        assert resultado == esperado

    @mark.calcular_bonus
    def test_quando_calcular_bonus_recebe_100000_deve_retornar_excepition(self):
        with pytest.raises(Exception):
            entrada = 100000

            funcionario_teste = Funcionario('Teste', '11/12/2003', entrada)
            resultado = funcionario_teste.calcular_bonus()

            assert resultado

    """def test_retorne_str(self):
        nome, data_nascimento, salario = 'Teste', '12/02/2000', 1000
        esperado = 'Funcionario(Teste, 12/02/2000, 1000)'

        funcionario_teste = Funcionario(nome, data_nascimento, salario)
        resultado = funcionario_teste.__str__()

        assert resultado == esperado"""