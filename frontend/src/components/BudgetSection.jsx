
import { BudgetItem } from './BudgetItem.jsx'

// Componente para mostrar la sección de presupuestos mensuales
export function BudgetSection({ presupuestos, editarPresupuesto, eliminarPresupuesto }) {

    return (
        <section className="budget-section">

            <h2>Presupuestos mensuales</h2>

            {presupuestos.length === 0 ? (

                <p className="empty-message">
                    No hay presupuestos configurados para este mes.
                </p>

            ) : (

                <div className="budget-list">

                    {presupuestos.map((presupuesto) => (

                        <BudgetItem
                            key={presupuesto.id}
                            presupuesto={presupuesto}
                            editarPresupuesto={editarPresupuesto}
                            eliminarPresupuesto={eliminarPresupuesto}
                        />

                    ))}

                </div>

            )}

        </section>
    )
}

