# Sistema operativo de emociones
while True:
    nombre =input("Usuario:").strip().lower()
    contrasenia=input("Contrasenia:").strip()
    usuario="victor"
    clave="1234"
    if nombre == usuario and contrasenia == clave:
        print("acceso correcto/n")
        break
    else: 
        print("Datos incorrectos")
        #EMOCIONES HUMANAS 
while True:
    print("===MENU PRINCIPAL===")
    opcion =input("Elige una opcion:").strip()
    if opcion == "1":
      print("Elegiste Alegria") 
    elif opcion =="2":
        print("Elegiste Tristeza")
    elif opcion =="3": 
        print("Elegiste enojo") 
    elif opcion =="4":
        print ("Elegiste miedo")    
    elif opcion =="5":
        print ("Elegiste Ansiedad")
    elif opcion =="6": 
        print("Elegiste Optimismo")
    elif opcion =="7":
        print("Calma") 
    elif opcion =="8":
        print("Elegiste confusion")
    elif opcion =="9":
        print("Elegiste Frustracion")
    elif opcion =="9":
        print("Elegiste Motivacion") 
    elif opcion =="10":
        print("ELigiste calma") 
    elif opcion=="11":
        print("Elegiste gratiutd")
    elif opcion=="12":
        print("Saliendo...")
    else:
        print("Opcion invalida")              
  # historial emocional
  #Definir emociones 
emociones_positivas = alegria,optimismo
emociones_negativas = tristeza,desesperanza,negativad,pesimismo
emocion_usuario=input("Ingresa tu estado de animo:").strip().lower()
emociones = tristeza
emociones = desespenraza
emociones = ansiedad 
emociones = negatividad
if emocion_usuario in emociones_negativas:
  print ("estado de animo negativo")
else:
    print ("Esatdo de animo en registro")
# Historial de emociones 
print("===Como esta tu estado emocional hoy===")
print(" A) Alegre B)Cansado C)Desanimado D)Estresado E)Feliz") 
respuesta=input("Escoge una letra (A,B,C,D o E"). upper()
if respuesta == "A":
    print ("Que bueno que te sientas asi")
elif respuesta =="B":
    print ("Trata de dormir cada 8 horas")
elif respuesta == "C":
  print ("Siento que te sientas asi,intenta hacer cosas que mejoren tu estado de animo")
elif respuesta == "D": 
    print("Te recomiendo que hagas ejercicio fisico y/o intenste meditar")
else:
    print("Genial sigue asi")
    # Codigo de emociones replace
    mensaje = "Hoy me siento {A} ,ayer estaba {P},y hace una semana estaba ¨{A}"
    mensaje =mensaje.replace ("{A}" ,"Feliz")
    mensaje =mensaje.replace ("{P}", "Preocupado")
    mensaje =mensaje.replacd ("{A}", "Ansioso")
    print (Mensaje)
    #Ingreso de texto
    texto=input("Escribe una emocion")
    #Reemplaza la palabra 
    texto=Texto.replace("Tristeza","estresado")
    #Mostrar resultados
    print("Minusculas:",texto.lower())
    print("Mayusculas:",texto.upper())
