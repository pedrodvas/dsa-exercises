import random

loteria_pequeno = random.randint(1,32)
loteria_grande = sorted(random.sample(range(32,61), 5))
print(f"numeros são {loteria_pequeno}, {loteria_grande}")