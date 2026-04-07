# entrada
print("=" * 10, "PESQUISA DE OPINIÃO DA TUDOWEB", "=" * 10)

excelente = 0
bom = 0
ruim = 0

for entrevistados in range(50):
    print("-" * 30)
    print("ENTREVISTA NÚMERO", entrevistados + 1)
    print("-" * 30)
    nome = input("Digite seu nome: ")
    idade = input("Digite sua idade: ")
    opiniao = int(input("O que achou do atendimento da TudoWeb?\n1: EXCELENTE\n2: BOM\n3: RUIM\nDigite sua avaliação: "))

    while opiniao not in [1, 2, 3]:
        print("Valor de avaliação incorreto, tente novamente!")
        opiniao = int(input("Digite sua avaliação: "))

    match opiniao:
        case 1:
            print("Sua opinião foi registrada. Ficamos feliz em ajudar!")
            excelente += 1
        case 2:
            print("Sua opinião foi registrada. Obrigado!")
            bom += 1
        case 3:
            print("Sua opinião foi registrada. Buscaremos melhorar!")
            ruim += 1        
    
# saída
print("=" * 10, "RESULTADOS", "=" * 10)
print(excelente, "dos entrevistados reportaram um grau de satisfação EXCELENTE.")
print(ruim, "dos entrevistados reportaram um grau de satisfação RUIM.")