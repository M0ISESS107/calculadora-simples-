class decoradores():   # classe que contém os decoradores
   
    def pega_numero(self,fcoleta_numeros):   # decorator para ler dois números
        def wrapper():
            print("digite o primeiro numero")
            num1=fcoleta_numeros()   # chama a função original para ler o 1º número
            print("digite o segundo numero")
            num2=fcoleta_numeros()   # chama a função original para ler o 2º número
            return num1,num2,        # retorna os dois números como tupla
        return wrapper
        
    def operacao(self,fcalculo):   # decorator para escolher e executar a operação
        def wrapper(num1,num2):
            # pede ao usuário qual operação deseja realizar
            operacao=int(input("escolha a operação:\n" \
            "1-soma\n" \
            "2-subtração\n" \
            "3-multiplicação\n" \
            "4-divisão\n"))
            
            # executa a função original (calculo) com a operação escolhida
            resuntado= fcalculo(operacao,num1,num2)
            
            # mostra o resultado
            print(f"o resuntado e:\n{resuntado}")
            
            # pergunta se o usuário quer continuar ou encerrar
            op=int(input("1-fazer outra operação, 0-encerar o codigo."))
            if(op==0):
                print("obrigado por usar o meu codigo :)")

            return op   # retorna a opção escolhida (1 ou 0)
        return wrapper
