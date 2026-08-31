#funcion sin retorno 
def encabezado():
    print("*"*30)
    print("universidad privada del norte")
    print("*"*30)
#funcion con retorno y un parametro
def validar_nota(mensaje):
    while True:
        try:
            nota=float(input(mensaje))
            if nota>=0 and nota<=20:
                return nota
            else:
                print("Error, la nota esta fuera de rango[0-20]")
        except ValueError:
            print ("Error: ingresa un valor numerico ")
#funcion con retorno de 2 parametros 
def examen_final(proyecto_final,lab):
    nota_exa_final=proyecto_final*0.6+lab*0.4
    return nota_exa_final
#funcion con retorno 
def bono_cisco(nota_ef, tiene_cisco):
    if tiene_cisco=='s':
        nota_ef+=1
        if nota_ef>20:
            nota_ef=20
    return nota_ef
#funcion con retorno
def calcular_promedio(t1,t2,t3,ep,ef):
    promedio=t1*0.1+t2*0.1+t3*0.1+ep*0.2+ef*0.5
    return promedio
#funcion con retorno
def condicion(promedio):
    if promedio>=12:
        estado="Aprobado"
    else:
        estado="Desaprobado"
        return estado
    
encabezado()
nombre=input("ingresa nombre de estudiante:")
print("\n Ingreso de notas: ")
nota_t1=validar_nota("ingresar nota t1(10%):")
nota_t2=validar_nota("ingresar nota t2(10%):")
nota_t3=validar_nota("ingresar nota t3(10%):")
nota_ep=validar_nota("ingresar nota examen parcial(20%):")
print("ingreso de notas para el examen final:")
nota_proyecto=validar_nota("ingresar nota del proyecto final:")
nota_lab=validar_nota("ingresar nota del laboratorio: ")
while True:
    curso_cisco=input("tiene el certificado de cisco(s/n): ")
    if curso_cisco in ['s','n']:
        break
    print("Error, ingresar[s/n]..!!")
    nota_ef_calculado=examen_final(nota_proyecto,nota_lab)
    nota_ef_total=bono_cisco(nota_ef_calculado,curso_cisco)
    promedio_final=calcular_promedio(nota_t1,nota_t2,nota_t3,nota_ep,nota_ef_total)
    estado_alumno=condicion(promedio_final)  
    print("="*40)
    print("reporte final")
    print("estdiante: " , nombre)
    if curso_cisco=='s':
        print("felicitaciones tiene 1 pto extra..!!")
    print("nota de examen final:", nota_ef_total)
    print("promedio ponderado del curso:", estado_alumno)
    print("condicion del estudiante", estado_alumno)
    print("="*40)