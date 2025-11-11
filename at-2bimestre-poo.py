class Conta:
    def __init__(self, numero, titular, saldo_inicial=0.0):
        self._numero = numero
        self._titular = titular
        self._saldo = saldo_inicial
        print(f"Conta {self._numero} criada para {self._titular}.")

    def depositar(self, valor):
        if valor > 0:
            self._saldo += valor
            print(f"Depósito de R$ {valor:.2f} realizado para {self._titular}.")
        else:
            print("Operação não permitida! O valor do depósito deve ser positivo.")
        
        self.exibir_saldo()

    def sacar(self, valor):
        # Desafio Extra: Verificar se o saldo ficará negativo
        if valor > self._saldo:
            print(f"Operação não permitida! Saldo insuficiente: R$ {self._saldo:.2f}")
            return # Interrompe a execução do método
        
        # Verificar se o valor do saque é válido
        if valor <= 0:
            print("Operação não permitida! O valor do saque deve ser positivo.")
            return 
            
        # Se todas as verificações passarem:
        self._saldo -= valor
        print(f"Saque de R$ {valor:.2f} realizado por {self._titular}.")
        self.exibir_saldo()

    def exibir_saldo(self):
            print(f"-> Saldo atual de {self._titular}: R$ {self._saldo:.2f}")

# --- 2. SUBCLASSES (Herança) ---

class ContaCorrente(Conta):
    
    def __init__(self, numero, titular, saldo_inicial=0.0):
        # Chama o construtor da classe pai (Conta)
        super().__init__(numero, titular, saldo_inicial)
        # Atributo específico da ContaCorrente
        self._limite_saque = 500.00

    def sacar(self, valor):
        
        # 1. Regra específica da ContaCorrente
        if valor > self._limite_saque:
            print(f"Operação não permitida! Limite de saque desta conta é R$ {self._limite_saque:.2f}.")
            return # Interrompe a execução
        
        super().sacar(valor)

class ContaPoupanca(Conta):
    # Não precisamos do __init__ aqui, pois ele usará
    # exatamente o mesmo da classe pai (Conta)
    
    def render_juros(self):
        juros = self._saldo * 0.05
        self._saldo += juros
        print(f"Saldo após rendimento de 5%: R$ {self._saldo:.2f} (Juros: +R$ {juros:.2f})")

# --- 3. TESTES ---
print("\n" + "="*50)
print("       TESTANDO O SISTEMA BANCÁRIO (POO)")
print("="*50)

print("\n--- Testando Conta Poupança (Exemplo da Saída) ---")

cp_joao = ContaPoupanca(101, "João (Poupança)", 0)
cp_joao.depositar(1000) # Depósito de R$1000 realizado para João.
cp_joao.sacar(200)       # Saque de R$200 realizado. Saldo atual: R$800
cp_joao.render_juros()   # Saldo após rendimento: R$840

print("\n--- Testando Conta Corrente (Exemplo da Saída) ---")
cc_maria = ContaCorrente(202, "Maria (Corrente)", 700)
cc_maria.exibir_saldo()
print("Tentando sacar R$ 600...")
cc_maria.sacar(600)      # Tentando sacar R$600... Operação não permitida! Limite de R$500.

print("\n--- Teste Extra (Desafio Saldo Negativo) ---")
print("Tentando sacar R$ 800 (Saldo R$ 700)...")
cc_maria.sacar(800)      # Teste do desafio extra (saldo insuficiente)

print("\n" + "="*50)
print("Fim dos testes.")
print("="*50)