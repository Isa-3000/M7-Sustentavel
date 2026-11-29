import pyttsx3
import time
engine = pyttsx3.init()


def text_to_speech(introducao):
    pt = pyttsx3.init()
    pt.say(introducao)
    pt.runAndWait()


def introducao():
    print("Bem vindo ao quiz: Você tem hábitos sustentáveis?")
    text_to_speech("Bem vindo ao quiz: Você tem hábitos sustentáveis?")
    time.sleep(1)

    print("Nesse quiz você receberá seis perguntas de sim ou não")
    text_to_speech("Nesse quiz você receberá seis perguntas de sim ou não")
    time.sleep(1)

    print("A cada resposta que você der, se o hábito não for sustentável")
    text_to_speech("A cada resposta que você der, se o hábito não for sustentável")
    time.sleep(1)

    print("Você receberá uma resposta que explica o porque desse hábito não ser sustentável")
    text_to_speech("Você receberá uma resposta que explica o porque desse hábito não ser sustentável")
    time.sleep(1)

    print("Além de receber uma dica de como melhorar.")
    text_to_speech("Além de receber uma dica de como melhorar.")
    time.sleep(1)

    print("Tudo certo? Vamos lá!")
    text_to_speech("Tudo certo? Vamos lá!")
    time.sleep(1)
    print("  ")


introducao()

resposta1 = input("Você tem o costume de passar mais de 5 minutos tomando banho?").lower()
if resposta1 == "sim":
    print("  ")
    print("O motivo de ser recomendado passar menos de 5 minutos no banho")
    print("acontece pois, de acordo com o site 'SaneamentoSalva', em média")
    print("são gastos 9 litros de água por minuto para um banho,")
    print("ou seja, 90 litros de água no total!")
    print("É importante notar que essa média varia ao se considerar")
    print("a quantidade de pessoas no local ou o tipo de chuveiro usado.")
    print("  ")
elif resposta1 == "não":
    print("Você está ajudando o meio ambiente!")
else:
    print("Resposta não reconhecida")

resposta2 = input("Você tem o costume de separar seu lixo?").lower()
if resposta2 == "sim":
    print("Você está ajudando o meio ambiente!")
elif resposta2 == "não":
    print("  ")
    print("A necessidade de separar o lixo ocorre pois,"),
    print("ao se separar o lixo adequadamente, você permite"),
    print("que o reaproveitamento de materiais recicláveis,"),
    print("seja feita de forma mais eficaz, assim evitando"),
    print("que eles sejam contaminados por orgânicos"),
    print("além de facilitar o trabalho de catadores de lixo."),
    print("Mais informações no site do 'instituto de defesa de consumidores'.")
    print("  ")
else:
    print("Resposta não reconhecida")

resposta3 = input("Você descarta remédios vencidos no lixo comum ou pela pia?").lower()
if resposta3 == "sim":
    print("  ")
    print("O descarte inadequado de medicamentos, pode levar a")
    print(" riscos de saúde graves para toda uma comunidade, pois")
    print("o medicamento descartado pelo lixo comum, pode ser encontrado por")
    print("animais, que ao consumirem o produto sofreram problemas de saúde,")
    print("que podem acabar sendo fatais.")
    print("Além de que se chegar em um aterro sanitário o remédio pode")
    print("contaminar o solo ou até os lençóis freáticos.")
    print("o que pode contaminar a água que consumimos, pois")
    print("as estações de tratamento de água não conseguem tratar os remédios")
    print("assim deixando resíduos na água que geram efeitos negativos para")
    print("nós e para os peixes que entram em contato com a água contaminada.")
    print("Por isso é importante ir a pontos de coleta de remédios vencidos,")
    print("normalmente encontrados em pontos de saúde ou farmácias,")
    print("onde eles descartaram esses medicamentos de forma adequada.")
    print("Referências: DescartUFF e Comissão de Gestão Ambiental")
    print("  ")
elif resposta3 == "não":
    print("Você está ajudando o meio ambiente!")
else:
    print("Resposta não reconhecida")

resposta4 = input("Você troca seus aparelhos eletrônicos por novos regularmente?").lower()
if resposta4 == "sim":
    print("  ")
    print("A troca constante de aparelhos eletrônicos pode gerar duas")
    print("consequências principais no ambiente: o gasto de matéria-prima,"),
    print("que ocorre por conta da grande demanda na produção de novos")
    print("eletrônicos causada pela 'necessidade' de ter apenas do")
    print("novo e do melhor mesmo quando o aparelho funciona perfeitamente, e")
    print("a poluição do ambiente que ocorre por conta do descarte inadequado")
    print("desses aparelhos.")
    print("A maneira de resolver isso é: não descartando eletrônicos que")
    print("funcionam perfeitamente, apenas por estarem fora de moda")
    print("os eviando para reparos quando levemente danificado e")
    print("quando ele estiver realmente danificado deixar em pontos de")
    print("coleta de lixo eletrônico")
    print("Referência: terra.com.br")
    print("  ")
elif resposta4 == "não":
    print("Você está ajudando o meio ambiente!")
else:
    print("Resposta não reconhecida")

resposta5 = input("Você recicla seu lixo?").lower()
if resposta5 == "sim":
    print("Você está ajudando o meio ambiente!")
elif resposta5 == "não":
    print("  ")
    print("A reciclagem do lixo, começa ao separar o seu lixo adequadamente,")
    print("que foi mencionado anteriormente, mas também consiste em reutilizar")
    print("materias descartáveis, como plástico, vidro, metal e papel, para")
    print("outras funções, os usando como matéria prima para fazer novos")
    print("objetos, como vasos para plantar feitos de plástico,")
    print("assim, com a reciclagem você evita o desperdicio desnecessário")
    print("Referênica: BrasilEscola")
    print("  ")
else:
    print("Resposta não reconhecida")

resposta6 = input("Você já pensou sobre seus hábitos antes de fazer o quiz?").lower()
if resposta6 == "sim" or "não":
    print("  ")
    print("Independentemente de você já ter ou não pensado sobre seus")
    print("comportamentos diários e como eles afetam o meio ambiente")
    print("é sempre importante pensar sobre os nossos atos,")
    print("mesmo os mais pequenos, pois no final do dia,")
    print("somos todos resposáveis pelo cuidado do nosso planeta.")
    print("  ")
else:
    print("Resposta não reconhecida")
