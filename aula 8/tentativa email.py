cadastro = {'ana@email.com', 'joao@email.com','maria@email.com'}
tentativas = ["joao@meail.com","pedro@email.com","ana@email.com","lucas@email.com"]
for email in tentativas: 
    if email in cadastro: 
        print(f'{email} ja está cadastrado')
    else: 
        cadastro.add(email)
        print(f'{email} foi cadastrado com sucesso')

print(cadastro)