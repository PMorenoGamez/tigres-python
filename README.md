# How to Git

## Configuracion
`Ctrl + ñ` para abrir una consola nueva en VS Code

`git config --global user.name <tu-nombre>` para definir tu nombre  
`git config --global user.email <tu-email>` para definir tu email  
Este nombre aparecerá como autor de tus commits  
Para validar tus datos, usa `git config --global -l`

## Editar código

1. `git branch <nombre-de-rama>` para crear una rama nueva
2. `git switch <nombre-de-rama>` para cambiar a la rama nueva
3. Haz tus cambios
4. `git add <nombre-de-archivo>` para "preparar" tus cambios para el commit
5. `git commit -m "<Titulo> <Mensaje>"` para hacer válidos tus cambios en la rama activa. Puedes agregar un título y un mensaje
6. `git switch main` para regresar a la rama principal
7. `git merge <nombre-de-rama>` para fusionar tus cambios con el código principal
8. `git branch -d <nombre-de-rama>` para borrar la rama que ya no se va a usar

---
Los comentarios de commit soportan markdown para mejor visualización. Sigue [Esta guia](https://www.markdownguide.org/cheat-sheet/) si quieres hacer cambios más bonitos o editar este documento