fn main() {
    // memória stack (variavel do tipo copy no rust)
    let x: i32 = 4;
    let y: &i32 = &x; // copia de dados

    println!("O valor de x é {} - referencia {:p}", x, &x);
    println!("O valor de y é {} - referencia {:p}", y, y); //caso ao contrario a referencia de memória "&" pode ficar no paremetro i32 que vai funcionar igual

    println!("endereço de memória de x: {:p}", &x);
    println!("endereço de memória de y: {:p}", y);

    let t: &i32 = &y;
    println!("endereço de memória de y: {:p}", &t);

    let w: i32 = *y; // o "*" é uma desreferência com copy para w
    println!("o valor de y: {}, endereço de memória de y: {:p}", w, &w);
}

