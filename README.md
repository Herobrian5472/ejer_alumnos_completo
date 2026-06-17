# ejer_alumnos_completo

 Necesito crear un programa en Python para una tarea de gestión de estudiantes usando conceptos básicos como listas, bucles, condicionales, funciones, ordenar, lectura de archivos y escritura de archivos.

El programa tiene que gestionar a 20 estudiantes. Cada estudiante tiene:

    Nombre

    Nota del primer examen

    Nota del segundo examen

El programa debe incluir las siguientes opciones de menú:

    Agregar 20 estudiantes.

    Ordenar a los estudiantes por:

        Nombre (ascendente)

        Nota del primer examen (descendente)

        Nota del segundo examen (ascendente)

    Calcular y mostrar el promedio de cada estudiante y la moda de todos los promedios.

    Mostrar todos los nombres de estudiantes que contengan una letra especificada por el usuario (sin importar mayúsculas o minúsculas).

    Crear un archivo llamado "notas.txt" que contenga:

        Nombre original

        Promedio de nota invertido (en formato espejo)

        Nombre invertido

    Leer y mostrar el contenido de "notas.txt". Si el archivo no existe, mostrar un mensaje de error.

    Salir del programa.

Restricciones:

    Tiene que usar Python básico.

    Tiene que usar listas y funciones.

    No estoy seguro de si se permiten funciones incorporadas como sort(), split(), diccionarios o bibliotecas externas.

¿Qué estructura o enfoque sería buena para resolver esta tarea? 

-

1.
tiene que gestionar 20 estudiantes, fácil
estudiantes < 20:

2. 
ordenarlos por nombre, nota primera y nota segunda, puedo meter tres elementos en una lista? supongo que tengo que hacer lista de lista tipo [[nombre1,nota1.1,nota1.2],[nombre2,nota2.1,nota2.2]] y asi sucesivamente. no sé como hacer la ascendencia o decendencia, por ejemplo en los nombres, de la A a la Z, pero no me digas, trataré de buscar documentacion en internet, es parte de la practica.

3.
calcular promedio, facil... calcular moda? que es eso?

4.
mostrar los nombres que contengan la letra pedida por el usuario, facil (veo que va a requerir un menú luego de ingresar los 20 estudiantes, para que pueda elegir esa opción o salir)

5.
crear notas.txt justo lo que vimos en mi ultimo programa de frases.txt, es facil, se deberia crear una vez tenga los 20 alumnos y volcar ahí:
nombre original, promedio de nota en espejo (como en espejo?), nombre invertido (facil).

6.
leer y mostrar el contenido de "notas.txt", si no existe mostrar un error. aquí me confundí, creí que debía crearlo. o muestro el error y seguido de eso creo el notas.txt? me parecio contradictorio y engorroso, por que no crearlo de una?

7.
salir del programa, supongo que mediante el menú luego de ingresar los 20 alumnos, ya que el usuario debe tener la opcion de buscar por letra.

