use std::{io, path::Prefix::Verbatim};

fn main() {
    let mut nome: String = String::new();

    println!("QUal o seu nome?");

    io::stdin()
        .read_line(&mut nome)
        .expect("erro ao ler");

    println!("ola, {}", nome.trim());

    calculadora();
}

/*1. Calculadora de idade */
fn calculadora() {
    let nome_1: &str = "whaine";

    let ano_nascimento: i32 = 2002;
    let ano_atual: i32 = 2026;

    let idade_atual: i32 = ano_atual - ano_nascimento;

    println!("{} tem {} anos", nome_1, idade_atual);

    idade();
}
/*2. Verificar maior de idade*/
fn idade() {
    println!("Qual a sua idade?");

    let mut idade: String = String::new();

    io::stdin()
        .read_line(&mut idade)
        .expect("erro ao ler");

    let idade: i32 = idade
        .trim()
        .parse()
        .expect("digite um número válido");

    if idade >= 18 {
        println!("maior de idade")
    } else {
        println!("menor de idade")
    }

    soma();
}

/*3. Soma de números */
fn soma() {
    let mut num1: String = String::new();
    println!("Digite um número:");

    io::stdin()
        .read_line(&mut num1)
        .expect("erro ao ler");

    let num1: i32 = num1
        .trim()
        .parse()
        .expect("Digite um valor valido");

    let mut num2: String = String::new();
    println!("Digite outo número:");

    io::stdin()
        .read_line(&mut num2)
        .expect("erro ao ler");

    let num2: i32 = num2.trim().parse().expect("Digite um valor valido");

    if num2 == 0 {
        println!("não é possivel dividir por zero")
    } else {
        let soma: i32 = num1 + num2;
        let subtração: i32 = num1 - num2;
        let multiplicação: i32 = num1 * num2;
        let divisão: f32 = num1 as f32 / num2 as f32;

        println!("soma: {}", soma);
        println!("sutração: {}", subtração);
        println!("multiplicação: {}", multiplicação);
        println!("Divisão: {}", divisão);
    }

    media();
}

/*4 Média escolar */
fn media() {
    let mut n1: String = String::new();
    println!("Digite a primerira nota:");

    io::stdin()
        .read_line(&mut n1)
        .expect("Erro ao ler");

    let n1: i32 = n1
        .trim()
        .parse()
        .expect("Digite um valor valido");

    let mut n2: String = String::new();
    println!("Digite a segunda nota:");

    io::stdin()
        .read_line(&mut n2)
        .expect("Erro ao ler");

    let n2: i32 = n2
        .trim()
        .parse()
        .expect("Digite um valor valido");

    let mut n3: String = String::new();

    println!("Digite o terceiro valor:");

    io::stdin()
        .read_line(&mut n3)
        .expect("Erro ao ler");

    let n3: i32 = n3
    .trim()
    .parse()
    .expect("Digite um valor valido");

    let mut n4: String = String::new();

    println!("Digite a quarta nota:");

    io::stdin()
        .read_line(&mut n4)
        .expect("Erro ao ler");

    let n4: i32 = n4
        .trim()
        .parse()
        .expect("Digite um valor valido");

    let resultado: i32 = (n1 + n2 + n3 + n4) / 4;

    if resultado >= 7 {
        println!("Aprovado")
    } 
    else {
        println!("Reprovado")
    };

    verificar();
}

/*5. Verificar número positivo*/
fn verificar () {
    let mut ver: String = String::new();

    println!("Digite um número para verificar se é par ou impar:");

    io::stdin()
        .read_line(&mut Ver)
        .expect("Erro ao ler ");

    let ver: i32 = ver
        .trim()
        .parse()
        .expect("Digite um valor valido");

    if ver > 0 {
        println!("O número é positivo");
    }

    else if ver == 0 {
        println!("O número é zero");
    }

    else {
        println!("O número é negativo");
    }

    cadastro();
}

/*6. Cadastro simples */
fn cadastro() {
    /*--------Nome-------- */
    let mut nome_cadastro: String = String::new();

    println!("Bem vindo ao cadrastro!");
    println!("Digite seu nome:");

    io::stdin()
        .read_line(&mut nome_cadastro)
        .expect("Erro ao digitear");

    /*--------Idade-------- */
    let mut idade_cadastro: String = String::new();

    println!("Digite sua idade:");

    io::stdin()
        .read_line( &mut idade_cadastro)
        .expect("erro ao ler");

    let idade_cadastro: i32 = idade_cadastro
        .trim()
        .parse()
        .expect("Digite um valor valido");

    /*--------Altura-------- */
    let mut altura_cadastro: String = String::new();

    println!("Digite sua altura:");

    io::stdin()
        .read_line( &mut altura_cadastro)
        .expect("Erro ao ler");

    let altura_cadastro: f32 = altura_cadastro
        .trim()
        .parse()
        .expect("Digite um valor valido");



    /*--------Resultado-------- */
    println!("nome: {}", nome_cadastro);
    println!("idade: {}", idade_cadastro);
    println!("altura: {}", altura_cadastro);

    ano ();

/*7. Verificar ano */
}

fn ano () {
    let mut ano: String = String::new();

    print!("Digite o ano para ferificar:");

    io::stdin()
        .read_line(&mut ano)
        .expect("Erro ao ler");

    let ano: i32 = ano
        .trim()
        .parse()
        .expect("DIgite um valor valido");

    if ano > 2000 {
        println!("O ano é maior quer 2000");
    }

    else if ano == 2000 {
        println!("O ano é igal a 2000");
    }

    else{
        println!("O ano é manor que 2000");
    }

    login();
}

/*8. Sistema de login simples */
fn login (){
    let usuario_c: String = String::from("admin");
    let  senha_c: i32 = 12344;

    let mut usuario: String = String::new();

    println!("Difite seu usuario:");

    io::stdin()
        .read_line( &mut usuario)
        .expect("Erro ao ler");

    let mut senha: String = String::new();

    println!("Digite sua senha:");

    io::stdin()
        .read_line( &mut senha)
        .expect("Erro ao ler");

    let senha: i32 = senha 
        .trim()
        .parse()
        .expect("Digite um valor valido");

    if usuario.trim() == usuario_c && senha == senha_c {
        println!("Acesso permitido");
    }

    else {
        println!("Acesso negado");
    }

    temperatura();
}

/*9. Conversor de temperatura */
fn temperatura () {
    let mut celsius: String = String::new();

    println!("Digite a temperatura em Celsuius para converter para fahrenheit:");

    io::stdin()
        .read_line( &mut celsius)
        .expect("Erro ao ler");

    let celsius: f32 = celsius
        .trim()
        .parse()
        .expect("digite um valor valido");

    let fahrenheit: f32 = (celsius * 9 / 5 ) + 32;

    println!("A temperatura em fahrenheir é:{}", fahrenheit);

    par_impar();
}

/*11. Verificar par ou ímpar */
fn par_impar () {
    let mut par_impar: String = String::new();

    println!("Digite um número para verificar se é par ou impar:");

    io::stdin()
        .read_line( &mut par_impar)
        .expect("Erro ao ler");

    let par_impar: i32 = par_impar
        .trim()
        .parse()
        .expect("Digite um valor valido");

    if par_impar % 2 == 0 {
        println!("O número é par");
    }

    else {
        println!("O número é impar");
    }

    imc();
}

fn imc() {

    let mut nome = String::new();
    println!("Digite seu nome: ");

    io::stdin()
        .read_line( &mut nome)
        .expect("erro ao ler");

    let mut peso_str: String = String::new();
    println!("digite o seu peso:");

    io::stdin()
        .read_line(&mut peso_str)
        .expect("erro ao ler");

    let peso_str: f32 = peso;
        .trim()
        .parse()
        .expect("digite um valor valido");

    let mut altura_str: String = String::new();
    println!("Digite sua altura:")

    io::stdin()
        .read_line( &mut altura_str)
        .expect("erro ao ler");

    let altura_str: f32 = altura;
        .trim()
        .parse()
        .expect("digite uma valor valido")

    let imc: f32 = peso / (altura * altura);

    if imc >= 19.0 && imc <= 24.0 {
        println!("{} ésta com {:.2}: peso ideal ", nome, imc)
    }

    else if imc >= 25.0 && imc <= 29.0 {
        println!("{} ésta com {:.2}: sobrepeso ", nome, imc)
    }

    else if imc >= 30.0 && imc <=34.0 {
        println!("{} ésta com {:.2}: obesidade grau 1 ", nome, imc)
    }

    else if imc >= 35.0 && imc <= 39.0 {
        println!("{} ésta com {:.2}: obesidade grau 2 ", nome, imc)
    }

    else {
        println!("{} ésta com {:.2}: obesidade grau 3", nome, imc)
    }

}