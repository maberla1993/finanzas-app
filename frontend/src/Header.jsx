export function Header({ tema, cambiarTema }) {

    return (
        <header className="app-header">
            <h1>Mis finanzas</h1>

            <button
                className="theme-toggle"
                onClick={cambiarTema}
                aria-label={tema === 'claro' ? 'Activar modo oscuro' : 'Activar modo claro'}
            >
                {tema === 'claro' ? '🌙 Modo oscuro' : '☀️ Modo claro'}
            </button>
        </header>
    )
}
