#2. 
import pathlib #para manejar rutas de archivos
from datetime import datetime #llevar registro de fecha y hora

def screenshot_path(name: str) -> str: #recibo string y reotorno string
    out_dir = pathlib.Path("reports")/"screenshots" #ctodso los screenshots van a ir en reports/screenshots
    out_dir.mkdir(parents=True, exist_ok=True) #creo la carpeta si no existe
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S") #formateo la fecha y hora
    return f"{out_dir}/{timestamp}_{name}.png" #retorno la ruta del screenshot