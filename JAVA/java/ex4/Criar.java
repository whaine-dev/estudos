public class Criar {
    private String nome;
    private int codigo;
    private float preco = 0;
    private int quantidadEstoque = 0;
    private int adicionarEstoque = 0;
    private int removerrEstoque = 0;
    private String verificar;

    public void setAdicionarEstoque(int adicionarEstoque) {
        this.quantidadEstoque += adicionarEstoque;
    }

    public String getVerificar() {
        if (this.quantidadEstoque <= 0) {
            return "Estoque vazio";
        } else {
            return "Estoque com Produto";
        }
    }

    public void setRemoverrEstoque(int removerrEstoque) {
        this.quantidadEstoque -= removerrEstoque;
    }

    public void setQuantidadEstoque(int quantidadEstoque) {
        this.quantidadEstoque = quantidadEstoque;
    }
    public int getQuantidadEstoque() {
        return this.quantidadEstoque;
    }

    //========================================================

    public void setPreco(float preco) {
        this.preco = preco;
    }
    public float getPreco() {
        return preco;
    }
    //========================================================

    public void setCodigo(int codigo) {
        this.codigo = codigo;
    }
    public int getCodigo() {
        return codigo;
    }
    //========================================================

    public void setNome(String nome) {
        this.nome = nome;
    }
    public String getNome() {
        return nome;
    }
}
