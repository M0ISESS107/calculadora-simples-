from decoradores import *   # importa a classe decoradores do outro arquivo
 
class calc():   # define a classe principal da calculadora
 
    start= decoradores()  # cria uma instância da classe decoradores
   
    @start.pega_numero    # aplica o decorator que coleta dois números
    def coleta_numero():
        num= int(input())  # lê um número do usuário
        return num         # retorna o número digitado
    
    @start.operacao       # aplica o decorator que pergunta a operação e executa
    def calculo(operacao,num1,num2):
        match operacao:    # escolhe qual operação fazer com base no número digitado
            case 1:
                return num1+num2   # soma
            case 2:
                return num1-num2   # subtração
            case 3:
                return num1*num2   # multiplicação
            case 4: 
                return num1//num2  # divisão inteira
            
    def starts(coleta_numero,calculo):
        op=1                         # variável de controle para repetir ou encerrar
        while(op!=0):                # loop até o usuário digitar 0
           num1,num2=coleta_numero() # chama a função decorada → coleta 2 números
           op=calculo(num1,num2)     # executa a operação escolhida e atualiza "op"

    # executa o programa chamando a função starts
    starts(coleta_numero,calculo)
