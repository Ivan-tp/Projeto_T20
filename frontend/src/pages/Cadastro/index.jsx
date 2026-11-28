import { useEffect } from "react";
import FormAcesso from "../../components/FormAcesso/FormAcesso";

function Cadastro() {
    useEffect(() => {
        document.title = "Tormenta 20 | Cadastro"
    }, [])

    const fields = [
        {id: "Nome", input: "text"},
        {id: "Email", input: "email"},
        {id: "Senha", input: "password"}
    ]

    return (
        <FormAcesso 
            title="Cadastro" 
            fields={fields} 
            buttonText="Cadastrar" 
        />
    )
}

export default Cadastro;