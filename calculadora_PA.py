import math

def calcular_soma_pa(primeiro_termo, razao, num_termos):
  """
  Calcula a soma dos n primeiros termos de uma progressão aritmética.

  Args:
    primeiro_termo (float): O valor do primeiro termo (u1).
    razao (float): A razão da PA (r).
    num_termos (int): O número de termos a serem somados (n).

  Returns:
    float: A soma dos termos da PA.
  """
  soma = (num_termos / 2) * (2 * primeiro_termo + (num_termos - 1) * razao)
  return soma

def encontrar_n_da_soma_pa(soma, primeiro_termo, razao):
  """
  Calcula o número de termos (n) de uma PA a partir da soma, primeiro termo e razão.
  
  Args:
    soma (float): A soma dos termos da PA (Sn).
    primeiro_termo (float): O primeiro termo da PA (u1).
    razao (float): A razão da PA (r).
    
  Returns:
    int: O número de termos (n), se a solução for um número inteiro positivo.
         None: Caso contrário.
  """
  # A equação da soma da PA é transformada em uma equação de segundo grau:
  # r*n^2 + (2*u1 - r)*n - 2*Sn = 0
  
  a = razao
  b = 2 * primeiro_termo - razao
  c = -2 * soma

  # Calcula o delta da equação do segundo grau
  delta = b**2 - 4*a*c
  
  if delta < 0:
    return None
  
  # Calcula as raízes (os possíveis valores de n)
  n1 = (-b + math.sqrt(delta)) / (2 * a)
  n2 = (-b - math.sqrt(delta)) / (2 * a)

  # Retorna a raiz que seja um número inteiro e positivo
  if n1 > 0 and n1 == int(n1):
    return int(n1)
  if n2 > 0 and n2 == int(n2):
    return int(n2)
    
  return None

# --- Início do Programa ---
print("Bem-vindo à calculadora de Progressão Aritmética (PA)!")
print("Escolha uma opção:")
print("1 - Calcular a SOMA dos termos")
print("2 - Calcular o NÚMERO DE TERMOS a partir da soma")

try:
  opcao = int(input("\nDigite a sua opção (1 ou 2): "))

  if opcao == 1:
    u1 = float(input("Digite o primeiro termo da PA: "))
    r = float(input("Digite a razão da PA: "))
    n = int(input("Digite o número de termos a serem somados: "))
    
    soma_total = calcular_soma_pa(u1, r, n)
    print(f"\nA soma dos {n} primeiros termos da PA é: {soma_total}")
    
  elif opcao == 2:
    soma_pa = float(input("Digite o valor da soma total (Sn): "))
    u1_pa = float(input("Digite o primeiro termo da PA: "))
    r_pa = float(input("Digite a razão da PA: "))

    num_termos = encontrar_n_da_soma_pa(soma_pa, u1_pa, r_pa)
    
    if num_termos is not None:
      print(f"\nO número de termos somados para chegar a {soma_pa} é {num_termos}.")
    else:
      print("\nNão foi possível encontrar um número inteiro de termos com os dados fornecidos.")
      
  else:
    print("\nOpção inválida. Por favor, reinicie o programa e escolha 1 ou 2.")

except ValueError:
  print("\nEntrada inválida. Por favor, digite números para os valores.")