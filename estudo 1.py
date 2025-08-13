print("A seguir mostra uma lista de numeros")

lista=[1,2,3,4,5,6,7,8,9,10]

print(lista)

n1=input("A lista é numerada por posição indo de 0 à 9 sendo o 10 a 9º posição , deseja mudar algo?[S/N]")

while n1.lower()== "s":
    if n1.lower()== "s":
        mudar=int(input("Digite a posição que queira mudar: "))
        n2=int(input(f"qual o numero deseja colocar na posição [{mudar}]: "))

        #remove o numero se ja existir na lista
        if n2 in lista:
            lista.remove(n2)

        #coloca o novo numero na posição escolhida
        lista[mudar]= n2

        print(f"lista atualizada {lista}")
        n1=input("Caso queira mudar mais de um, digite [S/N]: ")
print(f"A lista nao foi mudada e continua {lista}")
