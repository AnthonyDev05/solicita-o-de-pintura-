# solicitação de pintura empresa alquima

historico = []

def solicitar_pintura():
     print("Solicitação de pintura")
     print("Por favor, responda as seguintes perguntas para solicitar sua pintura.")

     while True:
        cor_pintura = input("Qual tipo de pintura você deseja? (ex: preto, branco, fosco, cinza claro ou cinza escuro.): ").strip()

        if cor_pintura.lower() in ["preto", "branco", "fosco", "cinza claro", "cinza escuro"]:
              break
        print("Cor de pintura inválida. Por favor, escolha uma cor válida.")
     while True:
          destinatario = input("Qual é o destinatário da pintura? (ex: anotec, RT COLOR ou líder.): ").strip()
          if destinatario.lower() in ["anotec", "rt color", "líder", "lider"]:
               break
          print("Destinatário inválido. Por favor, escolha um destinatário válido.")

     data_solicitacao = input("Digite a data da solicitação (DD/MM/AAAA): ").strip()

     solicitacao = {
          "cor": cor_pintura,
          "destinatario": destinatario,
          "data": data_solicitacao
     }

     historico.append(solicitacao)

     print(f"Solicitação de separação pintura na cor {cor_pintura} agendada para {data_solicitacao} para o destinatário {destinatario}.")


def historico_solicitacoes():
     print("Histórico de solicitações")

     if len(historico) == 0:
          print("Nenhuma solicitação cadastrada.")
          return

     for numero, solicitacao in enumerate(historico, start=1):
          print(f"{numero}. Cor: {solicitacao['cor']} | Destinatário: {solicitacao['destinatario']} | Data: {solicitacao['data']}")


print("Bem-vindo ao solicitador de pinturas")
nome = input("Digite seu nome: ").strip()

print(f"Olá {nome}, seja bem vindo(A) ao solicitador de pinturas.")

while True:
     print("""
1. Solicitar pintura
2. Ver histórico de solicitações
3. Sair
""")

     opcao = input("Escolha uma opção (1, 2 ou 3): ").strip()

     if opcao == "1":
          solicitar_pintura()
     elif opcao == "2":
          historico_solicitacoes()
     elif opcao == "3":
          print("Saindo do programa. Até logo!")
          break
     else:
          print("Opção inválida. Por favor, escolha uma opção válida.")