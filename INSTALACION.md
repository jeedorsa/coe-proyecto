# Instalación del entorno del curso (Windows 10 u 11)

Unos 20 minutos. Todo se hace desde VS Code: primero se instala VS Code y, desde su terminal, Git, uv, Python 3.12 y los paquetes del curso.

## 1. Instalar VS Code

Descárgalo de https://code.visualstudio.com/ e instálalo con las opciones que trae. Deja marcada la casilla **«Agregar a PATH»**.

## 2. Instalar Git y uv desde la terminal de VS Code

Abre VS Code, menú **Terminal → Nueva terminal**, y pega esto:

```powershell
winget install -e --id Git.Git --accept-package-agreements --accept-source-agreements
winget install -e --id astral-sh.uv --accept-package-agreements --accept-source-agreements
$env:Path = [Environment]::GetEnvironmentVariable("Path","Machine") + ";" + [Environment]::GetEnvironmentVariable("Path","User")
git --version
uv --version
```

Debe mostrar la versión de Git y la de uv.

- Si Windows pide permiso de administrador y no lo tienes, pide a TI que instale Git y uv.
- Si dice que `winget` no existe, instala Git desde https://git-scm.com/downloads/win y uv con
  `powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"`. Luego cierra VS Code y vuelve a abrirlo.

## 3. Bajar este repositorio e instalar Python y los paquetes

En la misma terminal:

```powershell
cd $HOME
git clone https://github.com/jeedorsa/coe-proyecto
cd coe-proyecto
uv sync
uv run python verificar_entorno.py
code .
```

`uv sync` baja Python 3.12 si no lo tienes y crea la carpeta `.venv` con los paquetes del curso. El script de verificación debe terminar con **«Entorno listo»**. El último comando abre el proyecto en VS Code.

## 4. Extensiones y cuaderno de prueba

1. Si VS Code pregunta si confías en los autores de la carpeta, responde que sí.
2. Abajo a la derecha aparece **«¿Instalar las extensiones recomendadas?»**: elige **Instalar** (Python y Jupyter, de Microsoft). Si no aparece, búscalas en el panel de Extensiones.
3. Abre `00_prueba.ipynb`, pulsa **Seleccionar kernel → Python Environments → .venv** y luego **Ejecutar todo**. Debe correr sin errores.

## Si algo falla

Toma una captura del error y súbela al foro del aula virtual.
