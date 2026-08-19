import os
import time

def linha():
    print("===========================================================")



def saudacao():
    os.system('cls')
    linha()
    print ("SEJA BEM-VINDO A CALCULADORA DE IMC")
    linha()

    
def dados():
    os.system('cls')
    linha()
    print("PARA COMEÇAR VAMOS COLHER SEUS DADOS!")
    print("                                          ")
    peso = float(input("QUAL SEU PESO ATUAL?: "))
    altura = float(input("QUAL SUA ALTURA ATUAL?: "))
    return peso, altura

def calculo(a,b):
    print("CALCULANDO....")
    calc1 = b*b
    calc_final = a / calc1
    return calc_final
 
 
 
def classificar(imc):
    if imc <= 18.5:
        print(f"seu IMC é de: {imc}, isso significa que vc esta abaixo do seu peso ideal")
    elif imc <= 24.9:
        print(f"seu IMc é de: {imc}, parabens, você está no seu peso ideal")
    elif imc <= 29.9:
        print(f"seu IMC é de: {imc}, vc está com sobrepeso, tome cuidado!")        
    else:
        print(f"seu IMC é de: {imc}, você está obeso, procure um medico imediatamente!!")



while True:
    saudacao()
    time.sleep(1)
    peso, altura = dados()
    time.sleep(1)
    imc = calculo(peso, altura)
    time.sleep(1)
    classificar(imc)
    
    cont = input("deseja fazer o calculo novamente?: ").lower()
    if cont in ["n", "nao"]:
        os.system('cls')
        break
    elif cont not in ["s", "sim"]:
        print("opção inválida, encerrando o programa")
        break