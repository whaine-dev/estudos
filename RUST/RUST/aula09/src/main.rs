fn main() {
    retorno_string(12);
}

fn retorno_string (valor: i32) -> String {
    if valor == 12{
        return String::from("Esse número é maior que 10");
    }
    String::from("tese")
}