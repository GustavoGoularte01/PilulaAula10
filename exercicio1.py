def acao_semaforo(cor: str):
    cor = cor.lower()
    if cor == 'vermelho':
        return 'Pare'
    elif cor == 'amarelo':
        return 'Atencao'
    elif cor == 'verde':
        return 'siga'
    return 'cor invalida'
