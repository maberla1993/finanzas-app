
import { useState } from 'react'

// Componente para mostrar un presupuesto individual
export function BudgetItem({ presupuesto, editarPresupuesto, eliminarPresupuesto }) {

    const [editando, setEditando] = useState(false)
    const [nuevoLimite, setNuevoLimite] = useState(presupuesto.limite)

    return (
        <div className="budget-card">

            <h3>{presupuesto.categoria}</h3>

            <div className="budget-details">

                <p>
                    Gastado:
                    <strong>{presupuesto.gastado.toFixed(2)} €</strong>
                </p>

                <p>
                    Presupuesto:
                    <strong>{presupuesto.limite.toFixed(2)} €</strong>
                </p>

                <p>
                    Disponible:
                    <strong>{presupuesto.disponible.toFixed(2)} €</strong>
                </p>

            </div>

            <div className="budget-progress">
                <div
                    className="budget-progress-bar"
                    style={{
                        width: `${Math.min(presupuesto.porcentaje, 100)}%`
                    }}
                />
            </div>

            <p className="budget-percentage">
                {presupuesto.porcentaje.toFixed(1)} % utilizado
            </p>

            {editando ? (

                <div className="expense-edit-form">

                    <label htmlFor={`limite-${presupuesto.id}`}>
                        Nuevo límite mensual (€)
                    </label>

                    <input
                        id={`limite-${presupuesto.id}`}
                        type="number"
                        min="0.01"
                        step="0.01"
                        value={nuevoLimite}
                        onChange={(event) => {
                            setNuevoLimite(event.target.value)
                        }}
                    />

                    <div className="expense-actions">

                        <button
                            className="button-save"
                            onClick={() => {

                                if (
                                    nuevoLimite === '' ||
                                    Number(nuevoLimite) <= 0
                                ) {
                                    alert('Introduce un límite válido')
                                    return
                                }

                                editarPresupuesto(
                                    presupuesto.id,
                                    Number(nuevoLimite)
                                )

                                setEditando(false)
                            }}
                        >
                            Guardar
                        </button>

                        <button
                            className="button-cancel"
                            onClick={() => {
                                setNuevoLimite(presupuesto.limite)
                                setEditando(false)
                            }}
                        >
                            Cancelar
                        </button>

                    </div>

                </div>

            ) : (

                <div className="expense-actions">

                    <button
                        className="button-edit"
                        onClick={() => {
                            setNuevoLimite(presupuesto.limite)
                            setEditando(true)
                        }}
                    >
                        Editar presupuesto
                    </button>

                    <button
                        className="button-delete"
                        onClick={() => {
                            eliminarPresupuesto(presupuesto.id)
                        }}
                    >
                        Eliminar presupuesto
                    </button>

                </div>
                

            )}

        </div>
    )
}
