# Respostas — Reflexão sobre os paradigmas

**Nome: Vitor Cauã de Souza Arce**
**Matrícula: 2530751**

## 1. Orientação a objetos
Quais foram as vantagens e as dificuldades de resolver o problema com classes (semanas 1 e 2)?

Codigo modular e facil de ler e entender, a primeira dificuldade foi entender o metodo de acesso da variavel protegida principalmente pela inclusão do decorator `@property` que eu não tinha entendimento completo no inicio da atividade. Na semana 2 tive que ser um pouco mais engenhoso para encontrar uma maneira de armazernar a quantidade, nome do produto e o proprio objeto produto dentro do dicionario `self._itens`.

## 2. Programação funcional
Quais foram as vantagens e as dificuldades de resolver o problema com funções puras, sem classes e sem laços (semanas 3 e 4)?

Codigo fica consideravelmente mais compacto, e `NamedTuple` é uma maneira de armazenar lista de dados exepcional, e funções puras deixam o codigo bem mais previsivel. 
Mas o codigo fica um pouco mais dificil de ler de cara, principalmente se você passa muito tempo sem ver ele e retorna.

## 3. Comparação
Se o governo criasse uma nova categoria de produto (por exemplo, "redução de 30%"), o que você precisaria mudar em cada versão? Qual delas seria mais fácil de alterar? Por quê?

No `carrinho.py` seria necessario adicionar uma nova classe que sobrescreva `aliquota()` para acomodar a mudança. No `funcional.py` seria necessario apenas adicionar mais uma chave com o valor do desconto no dicionario constante `ALIQUOTAS ={}`. A adição de uma classe inteira para sobrescrever um unico valor se prova consideravelmente mais complexo do que simplesmente adicionar uma nova chave a um dicionario, então a mudança mais facil seria da versão `funcional.py`.

## 4. Alíquota zero
Explique, com suas palavras, por que um produto da cesta básica ainda executa o método `imposto()` em vez de "pular" o cálculo.

O metodo `imposto()` serve como uma calculadora universal para o valor dos impostos de um item, ele não considera o fato de que aliquota zero seria um valor "futil" de se calcular, ele apenas recebe um valor e devolve outro. Mas a sua verdadeira utilidade para o produto de cesta basica é verificar se a aliquota zero realmente está sendo aplicada pois ele deve sempre devolver 0.0 nesses casos.
