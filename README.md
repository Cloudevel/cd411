# cd411 - Introducción a Git

[![License: CC BY 4.0](https://img.shields.io/badge/Licencia-CC_BY_4.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)
[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/Cloudevel/cd411)
[![nbviewer](https://raw.githubusercontent.com/jupyter/design/master/logos/Badges/nbviewer_badge.svg)](https://nbviewer.org/github/Cloudevel/cd411/tree/main/)
[![Jupyter](https://img.shields.io/badge/Jupyter-bash_kernel-orange?logo=jupyter)](https://jupyter.org)
[![Git](https://img.shields.io/badge/Git-2.x-f05032?logo=git&logoColor=white)](https://git-scm.com)

Curso introductorio de *Git* desarrollado por [Cloudevel®](https://cloudevel.com). Cubre desde la instalación y configuración básica hasta flujos de trabajo colaborativos con repositorios remotos.

## Contenido

| Notebook | Tema |
|----------|------|
| `00` | Preliminares |
| `01` | Introducción a *Git* |
| `02` | Gestión de repositorios |
| `03` | Gestión de ramas |
| `04` | Referencias |
| `05` | Gestión de *tags* |
| `06` | Gestión del contexto de trabajo (*stash* y *worktree*) |
| `07` | Conflictos, correcciones y `rebase` |
| `08` | GitHub, *forks* y *pull requests* |
| `09` | Repositorios remotos (*HTTPS*, *SSH* y remoto local) |
| `10` | Herramientas avanzadas (*bisect* y *submodule*) |
| `11` | Flujos de trabajo |

Cada *notebook* incluye un ejercicio con una celda **Comprueba tu resultado**. Las soluciones están en [`soluciones/`](soluciones/).

## Requisitos

- Cuenta en [GitHub](https://github.com)
- *Git* 2.x o superior

## Ejecución

El entorno de trabajo es **GitHub Codespaces** o un [contenedor de desarrollo](https://containers.dev/) de *Visual Studio Code*. *Jupyter* corre dentro del contenedor. No se usa una máquina virtual.

### En GitHub Codespaces (recomendado)

Haz clic en el botón **Open in GitHub Codespaces**. El entorno se configura automáticamente con *Jupyter Lab*, el kernel de *bash* y las herramientas de *Git* que usa el curso.

Abre los cuadernos con la extensión de *Jupyter* del editor, o arranca `jupyter lab` dentro del contenedor y usa el puerto reenviado. No hace falta un *token* en el repositorio ni arrancar el servidor como *root*.

### En Visual Studio Code (Dev Containers)

Clona el repositorio, ábrelo en *Visual Studio Code* y elige **Reopen in Container**.

### Con pip (opcional)

Si prefieres un entorno local, instala las dependencias fijadas. También necesitas *Git* 2.x, `unzip`, `tree` y *coreutils* (`realpath`):

```bash
pip install -r requirements.txt
python -m bash_kernel.install
jupyter lab
```

## Cursos relacionados

- [cd421](https://github.com/Cloudevel/cd421) — GitHub avanzado
- [cd441](https://github.com/Cloudevel/cd441) — GitHub Actions

## Licencia

Esta obra está bajo una [Licencia Creative Commons Atribución 4.0 Internacional](http://creativecommons.org/licenses/by/4.0/).

&copy; José Luis Chiquete Valdivieso. 2017-2027.
