fn main() {
    let nome: &str = "keven whiane";

    let ano_nascimento: u16 = 2002;
    let mes_nascimento: u16 = 2;
    let dia_nascimento: u16 = 18;

    let ano_atual: u16 = 2026;
    let mes_atual: u16 = 5;
    let dia_atual: u16 = 17;

    let mut idade: u16 = ano_atual - ano_nascimento;
    
    if mes_nascimento >= mes_atual {
        idade -= 1;
    }
    else if dia_nascimento > dia_atual {
        idade -= 1;
    }

    println!("{} nasceu em no ano de {} e atualmente a sua idade é: {}", nome, ano_nascimento ,idade)
}