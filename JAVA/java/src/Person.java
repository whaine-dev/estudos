public class Person {
    private String endereco;
    private int numero;
    private String cep;
    private String bairro;
    private String cidade;
    private String estado;

    //====================================

    private String nome;
    private int idade;

    public void setName(String nome) {
        this.nome = nome;
    }

    public String getName(){
        return this.nome;
    }

    public void setIdade(int idade){
        this.idade = idade;
    }

    public int getIdade(){
        return this.idade;
    }




    public void setEndereco(String endereco){
        this.endereco = endereco;
    }

    public String getEndereco() {
        return this.endereco;
    }

    public void setNumero(int numero) {
        this.numero = numero;
    }

    public int getNumero(){
        return this.numero;
    }

    public void setCep(String cep) {
        this.cep = cep;
    }

    public String getCep() {
        return this.cep;
    }

    public void setBairro(String bairro) {
        this.bairro = bairro;
    }

    public String getBairro(){
        return this.bairro;
    }

    public void setCidade(String cidade) {
        this.cidade = cidade;
    }

    public String getCidade(){
        return this.cidade;
    }

    public void setEstado(String estado) {
        this.estado = estado;
    }

    public String getEstado() {
        return this.estado;
    }

    //======================================================================

}