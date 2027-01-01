fn main() {
    let nome: &str = "keven whiane";

    let ano_nascimento: u16 = 2002;
    let mes_nascimento: u16 = 2;
    let ano_atual: u16 = 2026;

    let resultado: u16 = ano_atual - ano_nascimento;

    println!("{} tem idade é: {}", nome ,resultado)
}