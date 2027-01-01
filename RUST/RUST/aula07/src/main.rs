fn main() {

    let mut x: i32 = 1;
    
    while x < 11 {

        println!("Hello, world! {}", x);

        if x >= 10 {
            break;
        }
        x += 1;
        
    }
    
}
