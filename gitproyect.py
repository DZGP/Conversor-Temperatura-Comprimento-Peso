def converter_temperatura():
    print("\nConversor de Temperatura")
    celsius = float(input("Digite graus Celsius: "))
    fahrenheit = (celsius * 9/5) + 32
    print(f"{celsius}°C = {fahrenheit}°F")

def converter_comprimento():
    print("\nConversor de Comprimento")
    metros = float(input("Digite metros: "))
    pes = metros * 3.28084
    print(f"{metros} metros = {pes} pés")

def converter_peso():
    print("\nConversor de Peso")
    quilos = float(input("Digite quilogramas: "))
    libras = quilos * 2.20462
    print(f"{quilos} kg = {libras} lb")

def menu():
    while True:
        print("\nConversor de Unidades")
        print("1. Temperatura (Celsius para Fahrenheit)")
        print("2. Comprimento (Metros para Pés)")
        print("3. Peso (Quilogramas para Libras)")
        print("4. Sair")
        opcao = input("Escolha uma opção: ")
        if opcao == '1':
            converter_temperatura()
        elif opcao == '2':
            converter_comprimento()
        elif opcao == '3':
            converter_peso()
        elif opcao == '4':
            print("Até logo!")
            break
        else:
            print("Opção inválida.")

if __name__ == "__main__":
    menu()