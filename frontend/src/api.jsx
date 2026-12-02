// Separamos responsabilidades para dejar App mas claro

const API_URL = 'http://127.0.0.1:8000'

export async function eliminarGastoAPI(id) {
    const respuesta = await fetch(`${API_URL}/gastos/${id}`, {
        method: 'DELETE'
    })

    if (!respuesta.ok) {
        throw new Error('No se ha podido eliminar el gasto')
    }
}

export async function eliminarIngresoAPI(id) {
    const respuesta = await fetch(`${API_URL}/ingresos/${id}`, {
        method: 'DELETE'
    })

    if (!respuesta.ok) {
        throw new Error('No se ha podido eliminar el ingreso')
    }
}


export async function editarGastoAPI(id, gastoActualizado) {
    const respuesta = await fetch(`${API_URL}/gastos/${id}`, {
        method: 'PUT',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify(gastoActualizado)
    })

    if (!respuesta.ok) {
        throw new Error('No se ha podido actualizar el gasto')
    }

    return await respuesta.json()
}

export async function editarIngresoAPI(id, ingresoActualizado) {
    const respuesta = await fetch(`${API_URL}/ingresos/${id}`, {
        method: 'PUT',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify(ingresoActualizado)
    })

    if (!respuesta.ok) {
        throw new Error('No se ha podido actualizar el ingreso')
    }

    return await respuesta.json()
}

///////////////////////
///////////////////////


// Obtener presupuestos de un mes y año determinados
export async function obtenerPresupuestosAPI(mes, anio) {
    const respuesta = await fetch(
        `${API_URL}/presupuestos?mes=${mes}&anio=${anio}`
    )

    if (!respuesta.ok) {
        throw new Error('No se han podido cargar los presupuestos')
    }

    return await respuesta.json()
}


// Crear un nuevo presupuesto
export async function crearPresupuestoAPI(presupuesto) {
    const respuesta = await fetch(`${API_URL}/presupuestos`, {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify(presupuesto)
    })

    if (!respuesta.ok) {
        const error = await respuesta.json()
        throw new Error(error.detail || 'No se ha podido crear el presupuesto')
    }

    return await respuesta.json()
}


// Editar un presupuesto existente
export async function editarPresupuestoAPI(id, presupuestoActualizado) {
    const respuesta = await fetch(`${API_URL}/presupuestos/${id}`, {
        method: 'PUT',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify(presupuestoActualizado)
    })

    if (!respuesta.ok) {
        const error = await respuesta.json()
        throw new Error(error.detail || 'No se ha podido actualizar el presupuesto')
    }

    return await respuesta.json()
}


// Eliminar un presupuesto
export async function eliminarPresupuestoAPI(id) {
    const respuesta = await fetch(`${API_URL}/presupuestos/${id}`, {
        method: 'DELETE'
    })

    if (!respuesta.ok) {
        throw new Error('No se ha podido eliminar el presupuesto')
    }

    return await respuesta.json()
}
