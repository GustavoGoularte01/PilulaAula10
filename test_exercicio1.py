from exercicio1 import acao_semaforo

def test_cor_vermelho():
    assert acao_semaforo ('Vermelho') == 'Pare'

def test_cor_amarelo():
    assert acao_semaforo ('amarelo') == 'Atencao'
def test_cor_errada():
    assert acao_semaforo('rosa') == 'cor invalida'