import FormAcesso from "../../components/FormAcesso/FormAcesso"

function Login() {
    const fields = [
        {id: "Email", input: "email"},
        {id: "Senha", input: "password"}
    ]

    return (
        <FormAcesso 
            title="Login" 
            fields={fields} 
            buttonText="Fazer login" 
        />
    )
}

export default Login