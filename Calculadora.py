def calculadora():
    print('CALCULADORA')
    res = int(input('Digite um número inicial: '))
    b = 0
    while b != 1:
        op = str(input('Digite o operador ou (sair) para terminar a conta: '))
        if op == 'sair':
            print('Resultado final:', res)
            break
        a = int(input('Digite um número qualquer: '))
        match op:
            case '+':
                res += a
                print(res)
            case '-':
                res -= a
                print(res)
            case '*':
               res *= a
               print(res)
            case '/':
                if a != 0:
                    res /= a
                    print(res)
                else:
                    print("Não é possível realizar divisão por zero")
            case '**':
                res **= a
                print(res)
