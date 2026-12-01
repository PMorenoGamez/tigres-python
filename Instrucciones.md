# Instrucciones para configurar computadora Linux para uso en pruebas de robots FRC

## Instalacion de paquetes - UNA SOLA VEZ
Desde la computadora con linux, ejecuta el archivo `main-setup`  
Esto va a:
- Instalar y activar un servidor SSH
- Configurar el firewall para recibir comandos SSH desde otros equipos
- Instalar utilidades para CAN

## Enviar archivos desde windows
Obtener direccion IP de maquina linux con `hostname -i`

En windows:  
`scp [archivo] [Usuario]@[Direccion IP]:[Carpeta]`  

> Ejemplo:  
`scp perrito.jpg tigres-6652@192.168.66.52:~/Pictures/`  
Donde `~` es la carpeta HOME

## Terminal remota
Desde windows:  
`SSH [usuario]@[direccion IP]`  
Va a pedir la contraseña de ese usuario en la segunda PC

Con esto abrimos una consola que controla la PC Linux de forma remota, podemos correr programas, editar archivos, cambiar configuraciones, etc.

## Iniciar CAN
Activa el adaptador CAN para transmitir y recibir datos ejecutando el archivo `start-can` 

## Ejecutar archivos
Desde la consola remota usa `ls` y `cd` para encontrar la carpeta con tu programa  
- Ejecutalo con java usando `java [Nombre del archivo]`
- Ejecutalo con python usando `python3 [nombre del archivo]`

## Tal vez no es necesario:
sudo apt update && sudo apt install usbutils -y