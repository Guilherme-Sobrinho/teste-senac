opcao1 = input("você tem ingresso?\n\n [a]sim\n [b]não\n\n-> ")
opcao2 = input("você é aniversariante?\n\n [a]sim\n [b]não\n\n-> ")

if opcao2 == 'a' or opcao1 == 'a': 
    print('Entrada liberada!')
else: 
    print('precisa comprar o ingresso')
