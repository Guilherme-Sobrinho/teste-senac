produto = {"nome": "Notebook", 
           "preco": 3500.00, 
           "estoque": 12}
print(produto,"\n")

produto["nome"] = "desktop"
produto["preco"] = 1000000000000000.00
produto.setdefault("Dísponivel", True)

print(produto)

