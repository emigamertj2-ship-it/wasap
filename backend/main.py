from fastapi import FastAPI, Request, UploadFile, File
from fastapi.templating import Jinja2Templates
from fastapi.responses import RedirectResponse
import shutil
import os
import subprocess
from datetime import datetime


app = FastAPI()

templates = Jinja2Templates(directory="frontend/templates")


UPLOAD_FOLDER = "uploads"


# Página principal
@app.get("/")
async def inicio(request: Request):

    archivos = []

    if os.path.exists(UPLOAD_FOLDER):

        for archivo in os.listdir(UPLOAD_FOLDER):

            ruta = os.path.join(UPLOAD_FOLDER, archivo)

            tamaño = os.path.getsize(ruta) // 1024

            fecha = datetime.fromtimestamp(
                os.path.getmtime(ruta)
            ).strftime("%d/%m/%Y %H:%M")


            archivos.append({
                "nombre": archivo,
                "tamaño": tamaño,
                "fecha": fecha
            })


    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "request": request,
            "archivos": archivos
        }
    )



# Subir archivo
@app.post("/subir")
async def subir_archivo(archivo: UploadFile = File(...)):

    ruta = os.path.join(
        UPLOAD_FOLDER,
        archivo.filename
    )


    with open(ruta, "wb") as buffer:

        shutil.copyfileobj(
            archivo.file,
            buffer
        )


    return RedirectResponse(
        url="/",
        status_code=303
    )



# Imprimir archivo
@app.get("/imprimir/{archivo}")
async def imprimir_archivo(archivo: str):

    ruta = os.path.join(
        UPLOAD_FOLDER,
        archivo
    )


    if os.path.exists(ruta):

        subprocess.run(
            ["lp", ruta]
        )


    return RedirectResponse(
        url="/",
        status_code=303
    )



# Eliminar archivo
@app.get("/eliminar/{archivo}")
async def eliminar_archivo(archivo: str):

    ruta = os.path.join(
        UPLOAD_FOLDER,
        archivo
    )


    if os.path.exists(ruta):

        os.remove(ruta)


    return RedirectResponse(
        url="/",
        status_code=303
    )
