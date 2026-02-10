
def display_cal(year_input, month_input): # função para mostrar o calendário na tela
    
    import calendar #biblioteca utilizada para trabalhar com calendário

    print(calendar.month(year_input, month_input))

def fetch_month(): # função para atribuir um valor a variável month_input
    while True: # loop que se segue até obter uma resposta certa
        try:
            month_input = int(input("Digite um mês: ")) # usuário atribui um mês
            if month_input < 1 or month_input > 12: # verificação se o mês está correto
                raise ValueError("O mês deve estar entre 1 e 12") # ocorre um erro
            return month_input # retorna o valor correto
        except ValueError:
            print("Valor digitado inválido, digite novamente") # mensagem de erro

def fetch_year(): # função para atribuir um valor a variável year_input
    while True:
        try:
            year_input = int(input("Digite um ano: "))
            if year_input < 1:
                raise ValueError("O ano deve ser um número inteiro e positivo")
            return year_input
        except ValueError:
            print("Ano digitado inválido, digite novamente")

month_input = fetch_month() 
year_input = fetch_year()

display_cal(year_input, month_input) # função que mostra o calendário na tela