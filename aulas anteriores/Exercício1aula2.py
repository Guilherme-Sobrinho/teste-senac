#Boletim escolar 
nota_boletim_primeiro_bimestre = float(input("Digite a nota do primeiro bimestre:\n"))
nota_boletim_segundo_bimestre = float(input("Digite a nota do segundo bimestre:\n"))
#media dos dois primeiros bimestres 
media_dos_bimestre = (nota_boletim_primeiro_bimestre + nota_boletim_segundo_bimestre)/2

if media_dos_bimestre >= 6:
    print(f"A média ficou em: {media_dos_bimestre}")
    print("PARABÉNS! Aluno aprovado")
else: 
    print(f"A média ficou em: {media_dos_bimestre}")
    print("Aluno reprovado")