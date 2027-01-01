use std::io;

fn main() {
    loop {
        println!("=====TABUADAS===== ");
        println!("1 - Tabuada de adição");
        println!("2 - Tabuada de subtração");
        println!("3 - Tabuada de multiplicação");
        println!("4 - Tabuada de divisão");
        println!("5 - sair");

        let mut opção: String = String::new();
        println!("Escolha uma opção: "); // AJUSTADO: Texto mais claro

        io::stdin()
            .read_line(&mut opção)
            .expect("Erro ao ler");

        let opção: i32 = opção
            .trim()
            .parse()
            .expect("Digite um número válido");

        // ADICIONADO: Condição para sair do loop
        if opção == 5 {
            println!("Saindo do programa. Até logo!");
            break; 
        }

        if opção == 1 {
            {
                
            }

        else if opção == 2 {
            let mut subtração: String = String::new();
            println!("Escolha o número da tabuada de subtração: ");

            io::stdin()
            .read_line( &mut subtração)
            .expect("Erro ao ler ");

            let subtração: i32 = subtração
            .trim()
            .parse()
            .expect("Digite um númeor valido");


            for subtraendo in 1..=10 {
                    println!("{} - {} = {}", subtração, subtraendo, (subtração - subtraendo));
                }
                }

        else if opção == 3 {
            
            let mut multiplicação: String = String::new();
            println!("Escolha o número da tabuada de multiplicação: ");

            io::stdin()
            .read_line( &mut multiplicação)
            .expect("Erro ao ler ");

            let multiplicação: i32 = multiplicação
            .trim()
            .parse()
            .expect("Digite um númeor valido");


        for multiplicador in 1..=10 {
                println!("{} x {} = {}", multiplicação, multiplicador, (multiplicador * multiplicação));
            
            }
            }

        else if opção == 4 {
            let mut divisão: String = String::new();
            println!("Escolha o número da tabuada de divisão: ");

            io::stdin()
            .read_line( &mut divisão)
            .expect("Erro ao ler ");

            let divisão: i32 = divisão
            .trim()
            .parse()
            .expect("Digite um númeor valido");


            for dividir in 1..=10 {
                    println!("{} / {} = {}", divisão, dividir, (divisão as f32 / dividir as f32));
                }
                }

        else {
            println!("Opção inválida")
        }
    }

    
    }
