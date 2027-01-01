fn main() {
    println!("função");

    soma(7, 5);
}

fn soma(x:i8, y:i8) {
    let r: i8 = x + y;
    println!("X + Y = {}", r);

    let n1: i16 = 25;
    let n2: i16 = 25;

    let r2: i16 = soma_2 (&n1,&n2);

    println!("n1 + n2 = {}", r2)
}

fn soma_2(x:&i16, y:&i16) -> i16{
    x + y
}