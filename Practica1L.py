"""Se ingresan notas ( del 1 al 10) de los alumnos de una comision hasta que se ingrese 0 para finalizar  (validar que toDA NOTA DISTINTA DE 0 ESTE EN RANGO).Al terminar informar: 
1: Cantidad total de alumnos evaluados y promedio genral ( validando si no se cargo ninguno)
2: La nota mas alta y la nota mas baja 
3: Cantidad y porcentaje de alumnos aprobados (nota>=6) y promocionados (nota>=8)"""

cant_alum=0
sumnotas=0
cant_aprob=0
cant_promo=0
nota1=int(input("Ingrese una nota (0 para finalizar):"))
while nota1!=0: 
    while nota1<1 or nota1>10:
        nota1=int(input("Ingrese nota valida"))
    cant_alum=cant_alum+1
    sumnotas=sumnotas+nota1 
    if cant_alum==1: 
        notalta=nota1 
        notabaja=nota1 
    else: 
        if nota1 > notalta: 
            notalta=nota1 
        if nota1<notabaja:
            notabaja=nota1
    if nota1>=6: 
        cant_aprob=cant_aprob+1 
    if nota1>=8:
        cant_promo=cant_promo+1
    nota1=int(input("Ingrese una nota(Ingrese 0 para finalizar):")) 
if cant_alum>0: #UTILIZO ESTO PARA VERIFICAR QUE SE HAYA INGRESADO ALGUN DATO ANTES DE CALCULAR EL PROMEDIO Y MOSTRARLO
    promedio=sumnotas/cant_alum 
    porcentaje_aprob=(cant_aprob*100)/cant_alum 
    porcentaje_promo=(cant_aprob*100)/cant_alum
    print("Cantidad de alumnos:",cant_alum) 
    print("Promedio general:",promedio)
    print("Nota mas alta:",notalta)
    print("Nota mas baja:",notabaja)
    print("Cantidad de aprobados:",cant_aprob) 
    print("Porcentaje de aprobados: ",porcentaje_aprob) 
    print("Porcentaje de promocionados:",porcentaje_promo)
    print("Cantidad de promocionados:",cant_promo)
else: 
    print("No se ingresaron alumnos")