
/*
fn main() {
    let x:i8= 34;
    let x:i16= 3434;
    let x:i32 = 343445669;
    let x:i64 = 3434456693399999999;
    println!("{}", x);
    tipos_escalares();
}

fn tipos_escalares(){
    let x: i8 = -42;	//Inteiro com sinal
    let x: i16 = 1_000;	//Inteiro com sinal
    let x: i32 = 42;	//Padrão para inteiros literais
    let x: i64 = 9_999_999;	//Grande capacidade
    let x: i64 = 9_999_999;	//Grande capacidade
    let x: isize = -1;	//Tamanho do ponteiro
    let b: u8 = 255;	//Sem sinal; usado para bytes
    let p: u16 = 8080;	//Sem sinal
    let id: u32 = 1_000_000;	//Sem sinal
    let ts: u64 = 1_700_000_000;	//Sem sinal; útil para timestamps
    let big: u128 = u128::MAX;	//Sem sinal; enorme
    let len = vec.len();	//Índices e tamanhos de coleções
    let x: f32 = 3.14;	//Ponto flutuante simples; IEEE 754
    let x: f64 = 2.71828;	//Padrão para floats literais; mais preciso
    let ok: bool = true;	//Condicionais, flags
    let c: char = 'ã';	//Unicode scalar value; delimitado por aspas simples

    tipos_compostos()
}

fn tipos_compostos() {
    let t = (1, "hi", 3.0);	//Tamanho fixo; tipos heterogêneos; acesso por
    let a: [i32; 3] = [1, 2, 3];	//Tamanho fixo em tempo de compilação; stack-allocated
    let s: &[i32] = &a[0..2];	//Visão de um array ou Vec; tamanho dinâmico, sempre como referência
    struct Point { x: f64, y: f64 }	//Tipo produto com campos nomeados; base da OOP em Rust
    struct Color(u8, u8, u8);	//Struct com campos posicionais (sem nomes)
    struct Marker;	//Sem dados; usado como marcadores de tipo ou com traits
    enum Direcao { Norte, Sul }	//Tipo soma; cada variante pode carregar dados diferentes

    tipos_de_texto()
}

fn tipos_de_texto(){
    let s: &str = "olá";	//String slice; referência a bytes UTF-8; tamanho conhecido em compilação ou em runtime
    let s = String::from("olá");	//String ownable, crescível; wrapper de Vec<u8> garantido ser UTF-8
    let b: &[u8] = b"abc";	//Byte slice; dados binários brutos; não é necessariamente UTF-8
    let v: Vec<u8> = b"abc".to_vec();	//Buffer de bytes ownable; muito usado em I/O

    tipos_de_ponteiro_e_referencia()
}

fn tipos_de_ponteiro_e_referenia() {
    let r: &i32 = &x;	//Referência compartilhada; pode haver N simultâneas
    let r: &mut i32 = &mut x;	//Referência exclusiva; apenas 1 ao mesmo tempo
    let b = Box::new(5);	//Ponteiro inteligente; aloca T na heap; único dono
    let r = Rc::new(5);	//Shared ownership; não é thread-safe
    let a = Arc::new(5);	//Atomically reference counted; thread-safe
    let p: *const i32 = &x;	//Sem garantias do borrow checker; requer unsafe
    let p: *mut i32 = &mut x;	//Sem garantias do borrow checker; requer unsafe

    Tipos_especiais_e_de_coleção()
}

fn tipos_especiais_e_de_coleção() {
    let v: Option<i32> = Some(42);	//Ausência de valor sem null; variantes Some(T) e None
    let r: Result<i32, String> = Ok(1);	//Tratamento de erros; variantes Ok(T) e Err(E)
    let v: Vec<i32> = vec![1,2,3];	//Vetor dinâmico na heap; cresce conforme necessário
    let m: HashMap<String,i32> = HashMap::new();	//Tabela hash; pares chave-valor; chaves únicas
    let s: HashSet<i32> = HashSet::new();	//Conjunto sem duplicatas baseado em hash
    fn f() -> () {}	//Tipo vazio; retorno implícito de funções sem valor
    fn loop_forever() -> ! { loop {} }	//Tipo que nunca retorna; usado com panic!, loop infinito etc.
    let t: Box<dyn Display> = Box::new(42);	//Despacho dinâmico via trait object; tamanho em runtime
    fn f(x: impl Display) {}	//Despacho estático; tipo concreto inferido em compilação
    let c = Cell::new(5);	//Mutabilidade interior (single-thread); tipos Copy
    let r = RefCell::new(5);	//Mutabilidade interior com borrow checking em runtime
    let m = Mutex::new(5);	//Exclusão mútua para dados compartilhados entre threads
    let l = RwLock::new(5);	//Múltiplos leitores ou um escritor; thread-safe
}*/