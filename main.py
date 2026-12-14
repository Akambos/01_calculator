print("----calculatrice----")
print("operation:+-*/")
nombre1= float(input("entrez le premier nombre:"))
operation=input("entrez l'operation +,-,*,/,**:")
nombre2= float(input("entrez le deuxieme nombre:"))
if operation=="+":
    print("resultat:",nombre1 +nombre2)
elif operation=="-":
    print("resultat:",nombre1-nombre2)
elif operation=="*":
    print("resultat:",nombre1*nombre2)
elif operation=="/":
    if nombre2==0:
         print("erreur: on ne divise pas par ZERO")
    else:
      print("resultat:",nombre1/nombre2)
elif operation=="**":
    print("resultat:",nombre1**nombre2)
else:
    print("operation inconnue")
