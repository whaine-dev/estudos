Exercício Java: Sistema de Gerenciamento de Produtos
Prática de POO
 Nível iniciante/intermediário


Contexto: você foi contratado para desenvolver uma parte do sistema de gerenciamento de estoque de uma loja. O sistema precisa controlar os produtos cadastrados e suas quantidades disponíveis.

1. Criar a classe Produto
Cada produto deverá possuir:
- Nome; ✅
- Código de identificação; ✅
- Preço; ✅
- Quantidade em estoque. ✅
Todos os atributos deverão ter acesso privado.

2. Funcionalidades obrigatórias
Sua classe deverá permitir:
1. Cadastrar um produto. ✅
2. Consultar os dados do produto. ✅
3. Consultar a quantidade disponível em estoque. ✅
4. Adicionar unidades ao estoque. ✅
5. Remover unidades do estoque. ✅
6. Atualizar o preço do produto. ✅
7. Verificar se existe estoque disponível. ✅

3. Regras de negócio
- O produto não poderá ser cadastrado com preço negativo ou quantidade negativa. ✅
- Não será permitido adicionar uma quantidade negativa ao estoque. ✅
- Não será permitido remover mais unidades do que existem disponíveis.
- O preço deverá ser maior que zero.✅
- Toda alteração deverá respeitar o encapsulamento.
- O sistema deverá informar quando o estoque estiver zerado.

4. Testes que você deverá realizar
Operação	Exemplo
Cadastrar	Notebook, código 101
Preço inicial	R$ 3.500
Estoque inicial	10 unidades
Adicionar estoque	+5 unidades
Remover estoque	-3 unidades
Atualizar preço	R$ 3.200
Consultar produto	Exibir todos os dados

5. Desafio extra
Implemente uma funcionalidade que calcule o valor total do estoque daquele produto.

Exemplo: 12 unidades × R$ 3.200 = R$ 38.400.

Regras do nosso treinamento:
- Sem código pronto.
- Sem dicas de implementação antes de você tentar.
- Você decide como organizar a classe e os métodos.
- Eu corrijo seu código e explico os erros.
Esse exercício simula uma funcionalidade bastante comum em sistemas comerciais, ERPs e sistemas de gestão de estoque.

Pode começar! Vamos ver como está seu domínio de classes, objetos e encapsulamento.