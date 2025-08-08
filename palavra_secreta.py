palavra_certa = "amor"
letras_descobertas = ''
tentativas = 0
limites_tentativas = 6  # Adicionado um limite de tentativas sensato

print('jogo da palavra secreta!')
print('dica: sentimento com 4 letras. \n')

while tentativas < limites_tentativas:
    # Mostra a palavra com sublinhados e letras descobertas
    palavra_formada = ''
    for letra_secreta in palavra_certa:
        if letra_secreta in letras_descobertas:
            palavra_formada += letra_secreta
        else:
            palavra_formada += '_'
    print(f'Palavra: {palavra_formada}')
    print(f'restantes: {limites_tentativas - tentativas}/{limites_tentativas}')
    print('-' * 30)

    # Verifica se o jogador ganhou
    if palavra_formada == palavra_certa:
        print('Parabéns, você descobriu a palavra secreta:', palavra_certa)
        print('Você usou', tentativas, 'tentativas.')
        break  
    letra = input('Digite uma letra: ').lower()  
    if len(letra) != 1 or not letra.isalpha():
        print('Por favor, digite apenas uma letra válida.')
        continue

    if letra in letras_descobertas:
        print(f'Você já usou a letra "{letra}". Tente outra.')
        continue
    letras_descobertas += letra
    tentativas += 1

    if letra in palavra_certa:
        print(f'Boa! A letra "{letra}" está na palavra.')
    else:
        print(f'A letra "{letra}" não está na palavra.')

# Se o loop terminar por falta de tentativas
if palavra_formada != palavra_certa:
    print('Você perdeu! A palavra certa era:', palavra_certa)