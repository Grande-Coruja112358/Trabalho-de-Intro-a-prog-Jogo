

jogador = {
    "vida": 100,
    "dano": 15
}


chefes = [
    {
        "nome": "Soberba",
        "titulo": "O Rei dos Reis",
        "vida": 50,
        "dano": 10,
        "tentacao": "Você poderia salvar o mundo. "
                    "Basta reconhecer que é superior a todos.",
        "fala": "Ajoelhe-se. Você não nasceu para estar "
                "no mesmo nível que eu.",
        "resistencia": "Você se recusa a se considerar um salvador."
    },

    {
        "nome": "Gula",
        "titulo": "A Boca Insaciável",
        "vida": 60,
        "dano": 12,
        "tentacao": "Você pode ter tudo. Comida, conforto, "
                    "riqueza e qualquer coisa que desejar.",
        "fala": "Por que se contentar com tão pouco? "
                "Tome tudo. Não deixe nada para trás.",
        "resistencia": "Você rejeita a necessidade de possuir tudo."
    },

    {
        "nome": "Avareza",
        "titulo": "O Senhor das Correntes",
        "vida": 55,
        "dano": 12,
        "tentacao": "Posso devolver aqueles que perdeu. "
                    "Tudo que precisa fazer é aceitar meu acordo.",
        "fala": "Eu posso devolver o que lhe foi tirado. "
                "Apenas me entregue sua espada.",
        "resistencia": "Você aceita que não pode recuperar o passado."
    },

    {
        "nome": "Preguiça",
        "titulo": "O Adormecido",
        "vida": 65,
        "dano": 8,
        "tentacao": "Descanse. Você já sofreu o suficiente. "
                    "Não precisa continuar.",
        "fala": "Deite-se. Deixe o mundo desaparecer. "
                "Ninguém espera mais nada de você.",
        "resistencia": "Você decide continuar, mesmo cansado."
    },

    {
        "nome": "Ira",
        "titulo": "O General da Ruína",
        "vida": 55,
        "dano": 15,
        "tentacao": "Destrua tudo. Faça-os sofrer como você sofreu.",
        "fala": "Você me odeia. Então prove. "
                "Transforme esse ódio em algo digno.",
        "resistencia": "Você se recusa a transformar sua dor em crueldade."
    },

    {
        "nome": "Inveja",
        "titulo": "O Reflexo",
        "vida": 60,
        "dano": 11,
        "tentacao": "Você poderia ter tido uma vida melhor. "
                    "Poderia ter sido outra pessoa.",
        "fala": "Olhe para o que lhe foi negado. "
                "Você realmente acredita que merece tão pouco?",
        "resistencia": "Você deixa de desejar uma vida que nunca teve."
    },

    {
        "nome": "Luxúria",
        "titulo": "A Senhora dos Desejos",
        "vida": 50,
        "dano": 10,
        "tentacao": "Abandone esta jornada. "
                    "Eu lhe darei tudo aquilo que deseja.",
        "fala": "Por que continuar em um mundo tão cruel? "
                "Aqui, nada precisa ser perdido.",
        "resistencia": "Você escolhe a realidade, mesmo que ela seja dolorosa."
    }
]




def mostrar_status():
    print("\n--- STATUS ---")
    print(f"Vida: {jogador['vida']}")
    print("--- --- --- --- --\n")


def combater(chefe):

    print("\n" + "=" * 40)
    print(f"{chefe['nome']} - {chefe['titulo']}")
    print("=" * 40)

    print(f"\n{chefe['fala']}")
    print(f"\nTentação: {chefe['tentacao']}")

    vida_chefe = chefe["vida"]

    while jogador["vida"] > 0 and vida_chefe > 0:

        mostrar_status()
        print(f"Vida do chefe: {vida_chefe}")

        print("\n1 - Atacar")
        print("2 - Resistir à tentação")
        print("3 - Defender")

        escolha = input("\nEscolha: ")

        if escolha == "1":

            vida_chefe -= jogador["dano"]

            print("\nVocê golpeia o chefe!")
            print(f"Dano causado: {jogador['dano']}")

        elif escolha == "2":

            print("\n" + chefe["resistencia"])

            vida_chefe -= 10

            print("Sua determinação causa 10 de dano!")

        elif escolha == "3":

            print("\nVocê assume uma posição defensiva.")

        else:

            print("\nEscolha inválida.")
            continue

        
        if vida_chefe > 0:

            if escolha == "3":

                dano_recebido = chefe["dano"] // 2

                print("\nO chefe ataca!")
                print("Você conseguiu reduzir o impacto.")

            else:

                dano_recebido = chefe["dano"]

                print("\nO chefe contra-ataca!")

            jogador["vida"] -= dano_recebido

            print(f"Dano recebido: {dano_recebido}")

    if jogador["vida"] <= 0:

        print("\nVocê caiu diante da entidade.")
        return False

    else:

        print(f"\n{chefe['nome']} foi derrotado!")
        return True




def iniciar_jornada():

    print("=" * 40)
    print("         A ÚLTIMA JORNADA")
    print("=" * 40)

    print("\nVocê atravessa as fronteiras do império.")
    print("A espada pesa em sua mão.")
    print("O mundo está em silêncio.\n")

    input("Pressione enter para continuar...")

    for chefe in chefes:

        resultado = combater(chefe)

        if resultado == False:

            print("\nSua jornada terminou.")
            return

        print("\nVocê continua sua jornada.")
        input("Pressione enter para avançar...")

    print("\n" + "=" * 40)
    print("       OS SETE FORAM DERROTADOS")
    print("=" * 40)

    print("\nO mundo permanece em silêncio.")
    print("Você venceu.")
    print("Mas não sabe o que restou da humanidade.")


iniciar_jornada()