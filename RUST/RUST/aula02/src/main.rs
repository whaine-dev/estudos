fn main() {
    let x:i32 = 5;

    let xx:i32 = x + 1;

    let xxx:i32 = xx * 2;

    let xxxx:i32 = xxx / 2;

    println!("O valor de x é: {}", xxxx);
    
    soma()
}

fn soma() {
    let x:i32 = 5;

    let x:i32 = x + 2;

    let x:i32 = x + 3;
    
    let x:i32 = x + 2;

    println!("O valor de x é: {}", x)
}
