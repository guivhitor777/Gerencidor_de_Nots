def verificar_situacao(med):
    if med >= 7:
        return "Aprovado"
    elif med >= 5 and med < 6.9:
        return "Se lascou"
    else:
        return "Desaprovado"

def calcular_media(lista):
    media = sum(lista)/len(lista)
    
    return media

