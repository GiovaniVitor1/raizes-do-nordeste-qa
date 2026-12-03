def processar_pagamento(valor, aprovado=True):
    if type(valor) is not int or valor <= 0:
        return {
            "status": "recusado",
            "mensagem": "Valor da compra inválido."
        }

    if not aprovado:
        return {
            "status": "recusado",
            "mensagem": "Pagamento recusado."
        }

    return {
        "status": "aprovado",
        "mensagem": "Pagamento aprovado com sucesso!"
    }