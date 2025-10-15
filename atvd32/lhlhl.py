# O sistema deve ler a média e a frequência do aluno. 
# Ele será aprovado se tiver média ≥ 7 e frequência ≥ 75%. Caso contrário, estará reprovado. Mostre a situação final.
media =float(input("digite sua média:"))
freq =float(input("digite sua frequencia em %:"))
if media >= 7 and freq >= 75:
    print("Aprovado.")
else:
   print("Reprovado") 