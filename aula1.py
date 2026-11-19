Nome_Produto = input("Digite o nome do produto: ")
preco_Produto = float(input("Digite o preço do produto: "))
percentual_desconto = float(input("Digite o Desconto que será dado: "))
preco_produto_descontado = preco_Produto - (preco_Produto*percentual_desconto/100) # desconto = valor inicial - (valor inicial * valor do desconto)

print("-----------------------------RESULTADO-----------------------------")
print(f"---{Nome_Produto}---")
print(f"---PARABÉNS! VOCÊ GANHOU UM DESCONTO DE {percentual_desconto}%.---")
print(f"---SEU TOTAL SAIU DE {preco_Produto} PARA {preco_produto_descontado}.---")
print("----------------------------FINALIZADO-----------------------------")



print("Pesadelo do cavaleiro é uma branch para teste de alteração e deletar uma branch, pois tenho muita dificuldade")