# main.py - archivo principal de la aplicación FastAPI que define los modelos de datos, los endpoints para gestionar gastos, ingresos y presupuestos.

from datetime import date
from fastapi import FastAPI, Depends, HTTPException
from fastapi.middleware.cors import CORSMiddleware # comunica el front con el back
from pydantic import BaseModel, Field, StringConstraints # permite definir validaciones para los campos de los modelos de datos.
from typing import Literal, Annotated # Literal permite definir un tipo de dato que solo puede tomar ciertos valores predefinidos.
from database import engine, Base, SessionLocal
from sqlalchemy.orm import Session
from sqlalchemy import func
from models import GastoDB, IngresoDB, PresupuestoDB

# Definimos un tipo de dato personalizado para los campos de texto que no pueden estar vacíos.
TextoObligatorio = Annotated[
    str,
    StringConstraints(strip_whitespace=True, min_length=1)
]

# BaseModel permite definir un modelo de datos que Pydantic validará automáticamente.
class Gasto(BaseModel):
    concepto: TextoObligatorio
    importe: float = Field(gt=0, allow_inf_nan=False) # el importe debe ser mayor que 0 y no puede ser infinito o NaN
    fecha: date
    categoria: Literal[
        "Alimentación",
        "Transporte",
        "Vivienda",
        "Ocio",
        "Salud",
        "Deporte",
        "Suscripciones",
        "Otros"
    ]

class Ingreso(BaseModel):
    concepto: TextoObligatorio
    importe: float = Field(gt=0, allow_inf_nan=False) # el importe debe ser mayor que 0 y no puede ser infinito o NaN
    fecha: date
    categoria: Literal[
        "Nómina",
        "Otros"
    ]
    
# Con el Field de Pydantic podemos definir validaciones adicionales para los campos del modelo. Por ejemplo, si intentas crear un presupuesto con un límite 
# de 0, FastAPI devolverá automáticamente un error HTTP 422 y no ejecutará el endpoint.
class Presupuesto(BaseModel):
    categoria: str = Field(min_length=1) # la categoría no puede estar vacía
    limite: float = Field(gt=0, allow_inf_nan=False)  # el límite debe ser mayor que 0 y no puede ser infinito o NaN
    mes: int = Field(ge=1, le=12) # el mes debe estar entre 1 y 12
    anio: int = Field(ge=2000) # desde el año 2000 en adelante

app = FastAPI() # creamos la aplicación

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"], # autorizamos la url de nuestro frontend
    allow_credentials=True, # permite envío de credenciales
    allow_methods=["*"], # permite GET, POST, PUT y DELETE
    allow_headers=["*"], # permite cabeceras de las peticiones
)

# crea las tablas en la base de datos según los modelos definidos en models.py.
Base.metadata.create_all(bind=engine) 

# esta función permite obtener una sesión de base de datos para realizar operaciones CRUD.
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/")
def inicio():
    return {"mensaje": "API de Finanzas funcionando"}

#endpoint para listar gastos
@app.get("/gastos")
def listar_gastos(db: Session = Depends(get_db)):
    gastos = db.query(GastoDB).all()  # consulta todos los registros de la tabla "gastos"

    return gastos

#endpoint para registrar un gasto
@app.post("/gastos")
def registrar_gasto(gasto: Gasto, db: Session = Depends(get_db)):
    
    nuevo_gasto = GastoDB(
        concepto=gasto.concepto,
        importe=gasto.importe,
        fecha=gasto.fecha,
        categoria=gasto.categoria
    )
    
    db.add(nuevo_gasto) # añadir el objeto a la sesión
    db.commit() # confirmar los cambios
    db.refresh(nuevo_gasto) # actualizar el objeto con los datos generados por la base de datos
    
    return nuevo_gasto

#endpoint para eliminar un gasto
@app.delete("/gastos/{gasto_id}")
def eliminar_gasto(gasto_id: int, db: Session = Depends(get_db)):
    
    gasto_eliminado = db.query(GastoDB).filter(GastoDB.id == gasto_id).first()
    
    if gasto_eliminado is None: #si el idem del gasto a eliminar no existe lanzamos excepción
        raise HTTPException(status_code=404, detail="Gasto no encontrado")
    
    db.delete(gasto_eliminado)
    db.commit()
    
    return gasto_eliminado

#endpoint para editar un gasto
@app.put("/gastos/{gasto_id}")
def actualizar_gasto(gasto: Gasto, gasto_id: int, db: Session = Depends(get_db)):
    
    gasto_editado = db.query(GastoDB).filter(GastoDB.id == gasto_id).first()
    
    if gasto_editado is None:
        raise HTTPException(status_code=404, detail="Gasto no encontrado")
    
    gasto_editado.concepto = gasto.concepto
    gasto_editado.importe = gasto.importe
    gasto_editado.fecha = gasto.fecha
    gasto_editado.categoria = gasto.categoria

    db.commit() 
    db.refresh(gasto_editado)
    
    return gasto_editado
    
#####################################
#####################################

#endpoint para registrar un ingreso
@app.post("/ingresos")
def registrar_ingreso(ingreso: Ingreso, db: Session = Depends(get_db)):
    
    nuevo_ingreso = IngresoDB(
            concepto=ingreso.concepto,
            importe=ingreso.importe,
            fecha=ingreso.fecha,
            categoria=ingreso.categoria
        )
    
    db.add(nuevo_ingreso)
    db.commit()
    db.refresh(nuevo_ingreso)
    
    return nuevo_ingreso

#endpoint para listar ingresos
@app.get("/ingresos")
def listar_ingresos(db: Session = Depends(get_db)):
    ingresos = db.query(IngresoDB).all()  # consulta todos los registros de la tabla "ingresos"

    return ingresos

#endpoint para eliminar un ingreso
@app.delete("/ingresos/{ingreso_id}")
def eliminar_ingreso(ingreso_id: int, db: Session = Depends(get_db)):
    
    ingreso_eliminado = db.query(IngresoDB).filter(IngresoDB.id == ingreso_id).first()
    
    if ingreso_eliminado is None: #si el idem del gasto a eliminar no existe lanzamos excepción
        raise HTTPException(status_code=404, detail="Ingreso no encontrado")
    
    db.delete(ingreso_eliminado)
    db.commit()
    
    return ingreso_eliminado

#endpoint para editar un ingreso
@app.put("/ingresos/{ingreso_id}")
def actualizar_ingreso(ingreso: Ingreso, ingreso_id: int, db: Session = Depends(get_db)):
    
    ingreso_editado = db.query(IngresoDB).filter(IngresoDB.id == ingreso_id).first()
    
    if ingreso_editado is None:
        raise HTTPException(status_code=404, detail="Ingreso no encontrado")
    
    ingreso_editado.concepto = ingreso.concepto
    ingreso_editado.importe = ingreso.importe
    ingreso_editado.fecha = ingreso.fecha
    ingreso_editado.categoria = ingreso.categoria

    db.commit() 
    db.refresh(ingreso_editado)
    
    return ingreso_editado

#####################################
#####################################

# endpoint para listar presupuestos con sus gastos reales
@app.get("/presupuestos")
def listar_presupuestos(
    mes: int,
    anio: int,
    db: Session = Depends(get_db)
):
    presupuestos = db.query(PresupuestoDB).filter(
        PresupuestoDB.mes == mes,
        PresupuestoDB.anio == anio
    ).all()

    resultado = []

    for presupuesto in presupuestos:

        # calcular el gasto acumulado de la categoría
        gasto_total = db.query(
            func.sum(GastoDB.importe) # func.sum() permite sumar los importes de todos los gastos que coincidan con la categoría y el periodo.
        ).filter(
            GastoDB.categoria == presupuesto.categoria,
            GastoDB.fecha.like(f"{anio}-{mes:02d}-%")
        ).scalar() or 0 # or 0: evita obtener None cuando todavía no hay gastos en esa categoría.

        # calcular el dinero disponible
        disponible = presupuesto.limite - gasto_total

        # calcular el porcentaje consumido
        porcentaje = (gasto_total / presupuesto.limite) * 100

        resultado.append({
            "id": presupuesto.id,
            "categoria": presupuesto.categoria,
            "limite": presupuesto.limite,
            "gastado": round(gasto_total, 2),
            "disponible": round(disponible, 2),
            "porcentaje": round(porcentaje, 2),
            "mes": presupuesto.mes,
            "anio": presupuesto.anio
        })

    return resultado



# endpoint para registrar un presupuesto
@app.post("/presupuestos")
def registrar_presupuesto(presupuesto: Presupuesto, db: Session = Depends(get_db)):
    
    # comprobar si ya existe un presupuesto para esa categoría y periodo
    presupuesto_existente = db.query(PresupuestoDB).filter(
        PresupuestoDB.categoria == presupuesto.categoria,
        PresupuestoDB.mes == presupuesto.mes,
        PresupuestoDB.anio == presupuesto.anio
    ).first()

    if presupuesto_existente:
        raise HTTPException(
            status_code=400,
            detail="Ya existe un presupuesto para esta categoría y periodo"
        )

    nuevo_presupuesto = PresupuestoDB(
        categoria=presupuesto.categoria,
        limite=presupuesto.limite,
        mes=presupuesto.mes,
        anio=presupuesto.anio
    )

    db.add(nuevo_presupuesto)
    db.commit()
    db.refresh(nuevo_presupuesto)

    return nuevo_presupuesto


# endpoint para editar un presupuesto
@app.put("/presupuestos/{presupuesto_id}")
def actualizar_presupuesto( presupuesto_id: int, presupuesto: Presupuesto, db: Session = Depends(get_db)):
    
    # buscar el presupuesto a editar por su id
    presupuesto_editado = db.query(PresupuestoDB).filter(
        PresupuestoDB.id == presupuesto_id
    ).first()

    # si no se encuentra el presupuesto, lanzar una excepción HTTP 404
    if presupuesto_editado is None:
        raise HTTPException(
            status_code=404,
            detail="Presupuesto no encontrado"
        )

    # comprobar que no exista otro presupuesto con la misma categoría y periodo
    presupuesto_existente = db.query(PresupuestoDB).filter(
        PresupuestoDB.categoria == presupuesto.categoria,
        PresupuestoDB.mes == presupuesto.mes,
        PresupuestoDB.anio == presupuesto.anio,
        PresupuestoDB.id != presupuesto_id
    ).first()

    if presupuesto_existente:
        raise HTTPException(
            status_code=400,
            detail="Ya existe otro presupuesto para esta categoría y periodo"
        )

    presupuesto_editado.categoria = presupuesto.categoria
    presupuesto_editado.limite = presupuesto.limite
    presupuesto_editado.mes = presupuesto.mes
    presupuesto_editado.anio = presupuesto.anio

    db.commit()
    db.refresh(presupuesto_editado)

    return presupuesto_editado



# endpoint para eliminar un presupuesto
@app.delete("/presupuestos/{presupuesto_id}")
def eliminar_presupuesto( presupuesto_id: int, db: Session = Depends(get_db)):
    
    # buscar el presupuesto a eliminar por su id
    presupuesto_eliminado = db.query(PresupuestoDB).filter(
        PresupuestoDB.id == presupuesto_id
    ).first()
    
    # si no se encuentra el presupuesto, lanzar una excepción HTTP 404
    if presupuesto_eliminado is None:
        raise HTTPException(
            status_code=404,
            detail="Presupuesto no encontrado"
        )

    db.delete(presupuesto_eliminado)
    db.commit()

    return presupuesto_eliminado
