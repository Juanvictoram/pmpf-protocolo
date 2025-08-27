import random
import datetime

def main():
    print("Bem-vindo ao Simulador de Protocolo Virtual - Governo do Amazonas")
    print("Este programa simula a criação de um processo/protocolo baseado no manual oficial.")
    print("Siga os passos abaixo.\n")

    # Passo 1: Escolha do Órgão do Estado
    print("Passo 1: Escolha o Órgão/Entidade do Estado")
    orgaos = [
        "SEFAZ - Secretaria de Estado da Fazenda",
        "DETRAN-AM - Departamento de Trânsito do Amazonas",
        "PGE-AM - Procuradoria Geral do Estado",
        "PROCON-AM - Instituto de Defesa do Consumidor",
        "Outro (especifique)"
    ]
    for i, orgao in enumerate(orgaos, 1):
        print(f"{i}. {orgao}")
    escolha_orgao = int(input("Selecione o número do órgão: ")) - 1
    if escolha_orgao == len(orgaos) - 1:
        orgao_selecionado = input("Especifique o órgão: ")
    else:
        orgao_selecionado = orgaos[escolha_orgao]
    print(f"Órgão selecionado: {orgao_selecionado}\n")

    # Passo 2: Escolha do Assunto
    print("Passo 2: Escolha do Assunto")
    assuntos = [
        "Solicitação de IPVA",
        "Reclamação de Consumidor",
        "Processo Administrativo",
        "Certidão ou Documento",
        "Outro (especifique)"
    ]
    for i, assunto in enumerate(assuntos, 1):
        print(f"{i}. {assunto}")
    escolha_assunto = int(input("Selecione o número do assunto: ")) - 1
    if escolha_assunto == len(assuntos) - 1:
        assunto_selecionado = input("Especifique o assunto: ")
    else:
        assunto_selecionado = assuntos[escolha_assunto]
    print(f"Assunto selecionado: {assunto_selecionado}\n")

    # Passo 3: Verificação de Requisitos
    print("Passo 3: Verifique os Requisitos Necessários")
    print(" - Base legal: Simulada (ex: Decreto XYZ).")
    print(" - Taxa de expediente: Pode ser necessária (simule pagamento).")
    taxa = input("Há taxa de expediente? (sim/nao): ").lower()
    if taxa == "sim":
        print("Simule o pagamento: Gere um DAR fictício.")
        dar_num = random.randint(100000, 999999)
        print(f"Número do DAR gerado: {dar_num}\n")
    else:
        print("Sem taxa necessária.\n")

    # Passo Extra: Solicitação Inicial (Petição)
    print("Passo Extra: Solicitação Inicial (descreva o motivo do processo)")
    peticao = input("Digite uma breve descrição/petiçāo: ")
    print(f"Petiçāo registrada: {peticao}\n")

    # Passo 4: Anexando Documentos
    print("Passo 4: Anexe Documentos (simulado - liste caminhos de arquivos PDF)")
    documentos_obrigatorios = ["CPF/CNPJ", "Comprovante de Residência"]
    documentos_anexados = []
    for doc in documentos_obrigatorios:
        caminho = input(f"Anexe {doc} (digite o nome do arquivo PDF fictício): ")
        documentos_anexados.append(caminho)
    while True:
        extra = input("Anexar documento opcional? (sim/nao): ").lower()
        if extra == "sim":
            nome_doc = input("Nome do documento opcional: ")
            caminho = input("Digite o nome do arquivo PDF fictício: ")
            documentos_anexados.append(caminho)
        else:
            break
    print("Documentos anexados:")
    for doc in documentos_anexados:
        print(f" - {doc}")
    print("\n")

    # Geração do Processo
    print("Criando o Processo...")
    protocolo_num = f"PV-AM-{random.randint(1000000, 9999999)}-{datetime.date.today().year}"
    print(f"Processo criado com sucesso!")
    print(f"Número do Protocolo: {protocolo_num}")
    print("Você pode 'acompanhar' este processo usando este número (simulado).")
    print("Para assinar digitalmente, no sistema real, use o Assinador Digital com Certificado e-CPF/e-CNPJ.\n")

    # Simulação de Rastreamento
    rastrear = input("Deseja simular o acompanhamento do processo? (sim/nao): ").lower()
    if rastrear == "sim":
        print(f"Acompanhando {protocolo_num}:")
        print(" - Status: Em análise")
        print(" - Última atualização: " + datetime.datetime.now().strftime("%d/%m/%Y %H:%M"))
        print(" - Próximo passo: Aguarde resposta do órgão.")

if __name__ == "__main__":
    main()