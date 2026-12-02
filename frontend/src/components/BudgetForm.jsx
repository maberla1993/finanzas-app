/**
 * BudgetForm.jsx
 * Este componente representa un formulario para añadir presupuestos a categorías específicas.
 * Usamos mes y año que hemos seleccionado en el componente App.jsx para filtrar los presupuestos que se muestran en BudgetSection.jsx.
 */
import { useState } from 'react'
import { crearPresupuestoAPI } from '../api.jsx'

export function BudgetForm({
    categorias,
    mesSeleccionado,
    añoSeleccionado,
    actualizarPresupuestos
}) {

    const [categoria, setCategoria] = useState('')
    const [limite, setLimite] = useState('')

    const handleSubmit = async () => {

        if (!categoria) {
            alert('Selecciona una categoría')
            return
        }

        if (!limite) {
            alert('Introduce un límite mensual')
            return
        } else if (Number(limite) <= 0) {
            alert('Introduce un límite válido')
            return
        }

        /**
         * Enviamos la categoría, el límite y el periodo seleccionado.
         */
        try {
            const nuevoPresupuesto = await crearPresupuestoAPI({ //crearPresupuestoAPI() realiza la petición POST a FastAPI.
                categoria,
                limite: Number(limite),
                mes: mesSeleccionado,
                anio: añoSeleccionado
            })

            await actualizarPresupuestos() //actualizarPresupuestos() vuelve a consultar los presupuestos para mostrar el nuevo registro

            setCategoria('')
            setLimite('')

        /**
         * Si el backend detecta que ya existe un presupuesto para esa categoría y periodo, mostrará el error correspondiente.
         */
        } catch (error) {
            console.error('Error al crear el presupuesto:', error)
            alert(error.message)
        }
    }


    return (
        <section className="expense-form-card">

            <div className="form-header">
                <h3>Añadir presupuesto</h3>
                <p>Establece un límite de gasto para una categoría</p>
            </div>

            <div className="form-fields">

                <div className="form-field">
                    <label htmlFor="presupuesto-categoria">
                        Categoría
                    </label>

                    <select
                        id="presupuesto-categoria"
                        value={categoria}
                        onChange={(event) => {
                            setCategoria(event.target.value)
                        }}
                    >
                        <option value="">Selecciona una categoría</option>

                        {categorias.map((nombreCategoria) => (
                            <option
                                key={nombreCategoria}
                                value={nombreCategoria}
                            >
                                {nombreCategoria}
                            </option>
                        ))}
                    </select>
                </div>

                <div className="form-field">
                    <label htmlFor="presupuesto-limite">
                        Límite mensual (€)
                    </label>

                    <input
                        id="presupuesto-limite"
                        type="number"
                        min="0.01"
                        step="0.01"
                        placeholder="Ej.: 150"
                        value={limite}
                        onChange={(event) => {
                            setLimite(event.target.value)
                        }}
                    />
                </div>

            </div>

            <button
                className="expense-submit-button"
                onClick={handleSubmit}
            >
                Añadir presupuesto
            </button>

        </section>
    )
}
