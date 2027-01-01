/*fn main() {
    saudar("whaine");
    pontuacao(937);
}

fn saudar(nome: &str) {
    println!("seja bem-vindo(a) {}", nome);
}

fn pontuacao(pontos: i32) {
    println!("sua pontuação é: {}", pontos);

}*/

fn main() {
    resultado();
    entrada();
    
}

fn somar(a: i32, b: i32, c: i32, d: i32) -> i32 {
    a + b * c - d 
   
}

fn resultado() {
    let resultado: i32= somar(3,7, 5, 3);
    println!("3 + 7 * 5 - 3 = {}", resultado);
}



fn jogador(nome: &str) -> String {
    format!("jogador {} entrou na partida!", nome)
}

fn entrada () {
    let entrada = jogador("whaine");
    println!("{}", entrada);
    

}