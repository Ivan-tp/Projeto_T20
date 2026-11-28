import './styles.css'
import { useNavigate } from 'react-router-dom';

function Home() {
    const navigate = useNavigate()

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
                    <button id="btn-login" onClick={() => navigate('/login')}>Login</button>
                    <button id="btn-cadastro" onClick={() => navigate('/cadastro')}>Cadastro</button>
                </div>
            </nav>
        </header>
    )
}

export default Home;