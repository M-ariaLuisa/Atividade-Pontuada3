
# João Lucas Silva Santos
# Maria Luisa Santos Oliveira

import os
os.system("cls || clear")
import time
from dataclasses import dataclass

lista_avioes = []
list_assentos = []
reservas = [] 
@dataclass
class Dados_aviao:
    numero_av: str
    nome_passageiro: str


while True:
    print("===============")
    print("== Bem vindo ==")
    print("===============")
    print("1° - Registrar avião")
    print("\n2° - Registrar quantidade de assentos do aviao")
    print("\n3° - Reservar passagem")
    print("\n4° - Consultar avião")
    print("\n5° - Consultar passageiro")
    print("\n6° - Encerrar/Saída")
    print("===============")
    opcao = input("Deseja realizar qual operação?\n(digite o número correspondente):\n")

    match opcao:
        case "1":
            os.system("cls || clear")
            for i in range(4):
                print("===========")
                print("= sistema =")
                print("===========")
                aviao_regis = input(f"Digite o número do {i+1}° avião:\n")
                lista_avioes.append(aviao_regis)

                print("Salvando.")
                time.sleep(1)
                print("Salvando..")
                time.sleep(1)
                print("Salvando...")
                time.sleep(1)
                print("Cadastro salvo!!!")
                time.sleep(1)
                os.system("cls || clear")
        case "2":
            os.system("cls || clear")
            if len(lista_avioes) < 4:
                print("Registre primeiro os aviões (opção 1).")
                time.sleep(2)
                os.system("cls || clear")
                continue

            for i in range(4):
                os.system("cls || clear")
                print("===========")
                print("= sistema =")
                print("===========")
                aviao_assentos = int(input(f"Digite o número de assentos do avião {lista_avioes[i]}:\n"))
                list_assentos.append(aviao_assentos)

                print("Salvando.")
                time.sleep(1)
                print("Salvando..")
                time.sleep(1)
                print("Salvando...")
                time.sleep(1)
                print("Cadastro de assentos salvo!!!")
                time.sleep(1)
                os.system("cls || clear")

        case "3":
            os.system("cls || clear")
            aviao_consul = input("Deseja reservar passagem para qual avião (digite o número):\n")

            if aviao_consul in lista_avioes:
                indice = lista_avioes.index(aviao_consul)

                quant = int(input("Deseja reservar um total de quantas passagens?\n"))

                if quant > list_assentos[indice]:
                    print("Excesso no número de passagens disponíveis!")
                    time.sleep(2)
                    os.system("cls || clear")
                else:
                    for i in range(quant):
                        nome = input(f"Digite o nome do passageiro {i+1}:\n")
                        reserva = Dados_aviao(numero_av=aviao_consul, nome_passageiro=nome)
                        reservas.append(reserva)
                        print("Reservando.")
                        time.sleep(1)
                        print("Reservando..")
                        time.sleep(1)
                        print("Reservando...")
                        time.sleep(1)
                        print("Reserva realizada!!!\n")
                        time.sleep(1)
                    list_assentos[indice] -= quant

            else:
                print("Avião inexistente.")
                time.sleep(2)
                os.system("cls || clear")

                print("Lista de aviões:")
                for i in range(len(lista_avioes)):
                    print(f"{i+1}° --- Avião nº {lista_avioes[i]}")
                    if i < len(list_assentos):
                        print(f"Assentos disponíveis: {list_assentos[i]}")
                time.sleep(5)
                os.system("cls || clear")

        case "4":
            os.system("cls || clear")
            av_c = input("Digite o número do avião a ser consultado:\n")
            if av_c in lista_avioes:
                print("Avião encontrado!\n")
                print(f"Número do avião: {av_c}\n")
                print("Passageiros:")
                existe = False
                for r in reservas:
                    if r.numero_av == av_c:
                        print(f"- {r.nome_passageiro}")
                        existe = True
                if not existe:
                    print("Nenhum passageiro registrado nesse avião.")
            else:
                print("Avião inexistente.")
            time.sleep(3)
            os.system("cls || clear")

        case "5":
            os.system("cls || clear")
            nome = input("Digite o nome do passageiro:\n")
            encontrado = False
            print("\n=== Reservas encontradas ===")
            for r in reservas:
                if r.nome_passageiro.lower() == nome.lower():  
                    print(f"- Passageiro {r.nome_passageiro} reservou no avião {r.numero_av}")
                    encontrado = True
            if not encontrado:
                print("Nenhuma reserva encontrada para esse passageiro.")
            time.sleep(3)
            os.system("cls || clear")

        case "6":
            os.system("cls || clear")
            print("Encerrando o sistema...")
            time.sleep(2)
            break

        case _:
            os.system("cls || clear")
            print("Opção inválida!")
            time.sleep(2)
            os.system("cls || clear")