import './styles.css'

function FormAcesso({title, fields, buttonText}) {
    return (
        <div className="container">
            <fieldset>
                <legend><h1>{title}</h1></legend>
                <form action="" method="post">
                    <div className="form-input">
                        {fields.map((field) => (
                            <div className="form-input" key={field.id}>
                                <label htmlFor="" >{`${field.id}:`}</label>
                                <input type={field.input} />
                            </div>
                        ))}
                    </div>

                    <button type="submit">{buttonText}</button>
                </form>
            </fieldset>
        </div>
    )
}

export default FormAcesso;