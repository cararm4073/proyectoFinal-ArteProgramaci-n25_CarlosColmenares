El programa realizado para esta actividad sirve para calcular los perímetros y áreas de diferentes figuras. Los datos de estas figuras se obtienen desde un archivo .csv.

NOTA: Para poder usar este programa, es importante tener instalado tanto Python, como su librería pandas (encargada del manejo de los datos del archivo).
Para poder instalar estos dos elementos desde la terminal de Ubuntu (usando Windows, WSL: Windows Subsystem for Windows), hay que seguir estos pasos:
  1. Ejecutar este comando (suponiendo que ya hay una cuenta configurada): sudo apt update
  2. Ejecutar este comando: sudo apt install python3-pip
  3. Si se tiene configurado un entorno virtual en Python, ejecutar este comando: pip3 install pandas
  *. Si no se tiene configurado un entorno virtual, no ejecutar este comando hasta que esté configurado. Para configurarlo, seguir las instrucciones más abajo

NOTA: Para el manejo de versiones de este archivo, se usa Git y GitHub. No afecta el no tenerlos instalados si solo se va a ejecutar los archivos .py, pero si se van a editar, es recomendado usarlo y configurarlo.

Para el funcionamiento ideal de este programa (especialmente pandas), se creó y usó un entorno virtual. Para poderlo configurar al inicio, ejecutar:
  1. Ejecutar: python3 -m env env
  2. Ejecutar: source venv/bin/activate
  *. Una vez creado este entorno virtual, se puede instalar pandas y usar el programa de forma ideal.


Para usar este programa, seguir estos pasos:
  1. Ejecutar: ** python3 figurasPrincipales.py **
  *. El código se va a ejecutar automáticamente con los datos del archivo .csv que se encuentra en la misma carpeta. En caso de usar otros datos, es importante seguir la misma estructura y nombre de variables ('c', 't', 'r') para que el programa se pueda seguir ejecutando sin ningún problema. La estructura está detallada más adelante.
  *. Los cálculos de los perímetros y áreas se mostrarán automáticamente 

Los cálculos se realizan desde el archivo funciones.py, es recomendado no editar este archivo ya que ya contiene las fórmulas correctas para cada parte.

Para los datos que se encuentran en el archivo .csv, se sigue esta lógica:
  1. En el caso de un círculo, Medida1 será únicamente el radio, mientras que Medida2 deberá de ser = 0.
  2. Para los triángulos, se considera y deduce que se trabaja ÚNICAMENTE con un triángulo equilátero. Medida1 será la medida de los lados, mientras que Medida2 será el valor de su altura.
  3. En el caso del rectángulo, Medida1 puede ser tanto base como altura, al igual que Medida2.
