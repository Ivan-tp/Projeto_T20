import './styles.css'

function Home() {
    return (
        <header>
            <nav>
                <div className='nav-logo'>
                    <img src="" alt="" />
                    <h1>Tormenta 20</h1>
                </div>

                <div className="nav-links">
                    <ul>
                        <li><a href="">Link 1</a></li>
                        <li><a href="">Link 2</a></li>
                        <li><a href="">Link 3</a></li>
                    </ul>
                </div>

                <div className="nav-login">
                    <button id="btn-login">Login</button>
                    <button id="btn-criar-conta">Criar conta</button>
                </div>
            </nav>
        </header>
    )
}

export default Home;