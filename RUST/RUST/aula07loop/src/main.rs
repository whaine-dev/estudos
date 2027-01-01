use std::io;

fn main() {
    let mut valor_tabuada: String = String::new();
    println!("Escolha o número da tabuada: ");

    io::stdin()
    .read_line( &mut valor_tabuada)
    .expect("Erro ao ler ");

    let valor_tabuada: i32 = valor_tabuada
    .trim()
    .parse()
    .expect("Digite um númeor valido");


    for multiplicador in 1..=10 {
            println!("{} x {} = {}", valor_tabuada, multiplicador, (multiplicador * valor_tabuada));
        }
    }

