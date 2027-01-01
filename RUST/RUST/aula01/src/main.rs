const TIPO_DE_DADOS:i32 = 24;
static UMA_VARIAVEL_STATIC: i8 = 3;


fn main() {
    unsafe { // unsafe pode muldar uma variavel e ela deixa de ser constante
        const UMA_VARIAVEL_STATIC: i8 = 100;
        static TIPO_DE_DADOS:i32 = 298;
        println!("constante: {}", TIPO_DE_DADOS);
        println!("constante: {}", UMA_VARIAVEL_STATIC);   
        imprime(); 
    }
}

fn imprime() {
    println!("constante: {}", TIPO_DE_DADOS);
    println!("constante: {}", UMA_VARIAVEL_STATIC);
}