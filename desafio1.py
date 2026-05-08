# O metodo que implementei é um limitador de escopo, com ele as notas criticas não serão diluidas pela media simples,
# portanto se houver alguma nota critica, o escopo maximo da nota final é o maximo da nota critica (39).

def calcular_nota(respostas):
    # Considerei que todas as perguntas são invertidas para o topico de segurança que foi levantado.
    notas_reais = [100 - r for r in respostas]
    
    media = sum(notas_reais) / len(notas_reais)
    
    if 0 in notas_reais:
        return min(media, 39)
    
    return media


print(calcular_nota([0, 0, 0, 0, 100])) # Retorna 39 (Critico)
