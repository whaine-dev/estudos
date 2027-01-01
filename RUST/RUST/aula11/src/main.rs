fn main() {
    let r: i32 = mostra_na_tela(1);
    println!("O valor somado é: {}", r);
}

fn mostra_na_tela(x: i32) -> i32{
    if x > 10 {
        return 1
    }


    println!("O valor de x é: {}", x);
    x + mostra_na_tela(x + 1)

}
    

