#name is : johan mantilla 

#Were going to create a simple system that allows us to manage basic student information.

#The system will allow students to be registered, viewed, updated, and deleted.

#dictionary  
estudiantes ={  }

#add students

def agregar_estudiantes():
    #We added the student ID
    id_est=int(input("agregar ID estudiante"))
    
    if id_est in estudiantes: 
        print("ya existe")
  
   #Request name, age, and grade to be registered
    else:
        nombre=input("agrega nombre del estudiante:")
        edad=int(input("agregar edad del estudiantes:"))
        curso=input("agrega el curso")
        
    #In this dictionary we keep
        estudiantes [id_est]= {
            "nombre":nombre,
            "edad":edad,
            "curso":curso,
            }
       
        print("estudiate agregado ")




#show students

def mostrar_estudiantes():
    if not estudiantes:
        print("no hay estudiantes ")
#View the student and the list
    else:
        print("/n lista de estudiantes")
        print("-"*35)
    
    for id_est,datos in estudiantes.items():
            print(f"ID:{id_est}nombre{datos["nombre"]}edad{datos["edad"]}curso{datos["curso"]}")
            print("-"*35)

#update information
def actulizar_datos():
    id_est=(input("iD del estudiante"))

    if id_est in estudiantes:
    #update student

        nombre=input("nuevo nombre del estudiante")
        edad=int(input("nueva edad del estudiante"))
        curso=int(input("agrega nuevo curso del estudainte"))
        
        estudiantes=[id_est]["nombre"]=nombre 
        estudiantes=[id_est]["edad"]=edad
        estudiantes=[id_est]["curso"]=curso

        print("actulizado")
    else:
        print("no existe")


#eliminated student

def eliminar_estudiante():

    id_est=int(input("estduiante que eliminas:"))
    
    if id_est in estudiantes:
        del id_est [estudiantes] 
        print ("estudiante eliminado")
    else:
        print("no existe")
        
while True:
    print("\n")
    print("1. Agregar")
    print("2. Mostrar")
    print("3. Actualizar")
    print("4. Eliminar")
    print("5. Salir")

    opcion = input("Elige una opción:")

    if opcion == "1":
        agregar_estudiantes()
    

    elif opcion == "2":
        mostrar_estudiantes()

    elif opcion == "3":
       actulizar_datos()

    elif opcion == "4":
        eliminar_estudiante()

    elif opcion == "5":
        print(" Saliendo del programa...")
        break  

    else:
        print(" Opción inválida")