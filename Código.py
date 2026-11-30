def extrair_cadeia(cadeia, arquivo, arquivo_novo): # Def para selecionar a cadeia a ser analisada
    with open(arquivo, "r", encoding = "utf-8") as arq_entrada, open(arquivo_novo, "w", encoding = "utf-8") as arq_saida:
        for linha in arq_entrada:
            if linha.startswith("ATOM") and linha[21] == cadeia:
                arq_saida.write(linha[17:20] + "\n")

amin = {  # Dicionario dos aminoacidos em códigos de 3:1 letras         
    "ALA": "A", "ARG": "R", "ASN": "N", "ASP": "D", "CYS": "C",
    "GLN": "Q", "GLU": "E", "GLY": "G", "HIS": "H", "ILE": "I",
    "LEU": "L", "LYS": "K", "MET": "M", "PHE": "F", "PRO": "P",
    "SER": "S", "THR": "T", "TRP": "W", "TYR": "Y", "VAL": "V"
}

cadeia1 = input("Cadeia a ser extraída: ").upper().strip()
arquivo_entr1 = int(input("Digite 1 para 3A0G.pdb ou 2 para 2ZFB.pdb: "))
cadeia_selec = extrair_cadeia(cadeia1, arquivo_entr1, "saida1.txt")

while cadeia1 not in ["A", "B", "C", "D"] or arquivo_entr1 not in [1, 2]: #Sistema de condições para verificar a validade da cadeia e do arquivo selecionado
    print("Cadeia ou arquivo inválidos. Tente novamente.")
    cadeia1 = input("Cadeia a ser extraída: ").upper().strip()
    arquivo_entr1 = int(input("Digite 1 para 3A0G.pdb ou 2 para 2ZFB.pdb: "))
else:
    if arquivo_entr1 == 1:  #O usuário seleciona entre 1 e 2 para as opções de arquivos de hemoglobina, sendo 1 para 3A0G.pdb (Porco da Índia) e 2 para 2ZFB.pdb (Periquito).
        arquivo_entr1 = "3A0G.pdb"
        with open("saida1.txt", "r", encoding = "utf-8") as arq_saida:
            if arq_saida.read().strip() == "":
                print(f"A cadeia {cadeia1} não foi encontrada no arquivo {arquivo_entr1}.")
    elif arquivo_entr1 == 2:
        arquivo_entr1 = "2ZFB.pdb"
        with open("Saida 2ZFB.txt", "r", encoding = "utf-8") as arq_saida:
            if arq_saida.read().strip() == "":
                print(f"A cadeia {cadeia1} não foi encontrada no arquivo {arquivo_entr1}.")

print(f"A cadeia {cadeia1} foi extraída do arquivo {arquivo_entr1} e salva em 'saida1.txt'.")
