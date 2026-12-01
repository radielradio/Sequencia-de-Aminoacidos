# Cor para caso de match de aminoacidos nas duas hemoglobinas :D
Vermelho = "\033[1;31m"
Reset = "\033[0;0m"

arquivo1 = ()
arquivo2 = ()

# FUNÇÕES EXTERNAS

def extrair_cadeia(arquivo, cadeia, arquivo_novo): # Def para selecionar a cadeia a ser analisada  
    with open(arquivo, "r", encoding = "utf-8") as arq_entrada, open(arquivo_novo, "w", encoding = "utf-8") as arq_saida:
        arq_saida.write(f"-----Sequencia de aminoácidos da cadeia {cadeia} do arquivo {arquivo}-----\n\n")
        for linha in arq_entrada:
            if linha.startswith("ATOM") and linha[21] == cadeia:
                arq_saida.write(linha[17:20] + "\n")

def comparacao(arquivo1, arquivo2): # Def para comparar as duas cadeias de aminoacidos e identificar matches e porcentagem de matches
    with open(arquivo1, "r", encoding = "utf-8") as arq1, open(arquivo2, "r", encoding = "utf-8") as arq2:
        linhas1 = arq1.readlines()
        linhas2 = arq2.readlines()
        
        matches = 0
        
        for i in range(2, min(len(linhas1), len(linhas2))):
            amino1 = linhas1[i].strip()
            amino2 = linhas2[i].strip()
            
            if amino1 == amino2:
                print(f"{Vermelho}{amino1} || {amino2}{Reset}")
                matches += 1
            else:
                print(f"{amino1} || {amino2}")
                
        total = min(len(linhas1), len(linhas2)) - 2
        porcentagem = matches / total * 100
        
    return (f"Quantidade de matches dos {total} aminoacidos deste arquivo é de {matches} e a porcentagem de matches: {porcentagem:.2f}%")


# PRIMEIRO PASSO DO TRABALHO, SEPARAÇÃO E EXTRAÇÃO DE CADEIAS

print("\n***PROGRAMA DE EXTRAÇÃO DE CADEIAS E SEQUÊNCIAS DE AMINOÁCIDOS DE ARQUIVO PDB***\n\n")

arquivo_entr = int(input("Selecione o primeiro arquivo de hemoglobina. Digite 1 para o primeiro arquivo (3A0G.pdb) ou 2 para o segundo arquivo (2ZFB): "))

# Seleção dos arquiiivos de entrada a partir da escolha do usuario com numero 1 e 2
if arquivo_entr == 1:
    arquivo_entr = "3A0G.pdb"
    print("\nO arquivo selecionado foi 3A0G (hemoglobina do Porco da India).pdb")
    cadeia1_arq1 = input("\n Qual a primeira cadeia a ser extraída? (opções disponíveis: A, B) ").upper().strip()
    if cadeia1_arq1 == "A":
        print("\nA cadeia 'A' foi selecionada.")
        cadeia1_selec1_A = extrair_cadeia(arquivo_entr, cadeia1_arq1, "Saida arquivo 1 - cadeia A.csv")
        arquivo1 = ("Saida arquivo 1 - cadeia A.csv",)
        quest = input("\nDeseja extrair a segunda cadeia deste arquivo? (S/N): ").upper().strip()
        if quest == "S":
            cadeia1_selec1_B = extrair_cadeia(arquivo_entr, "B", "Saida arquivo 1 - cadeia B.csv")
            print("\nA cadeia 'B' também foi extraída.")
            arquivo1 += ("Saida arquivo 1 - cadeia B.csv",)
            
    elif cadeia1_arq1 == "B":
        print("\nA cadeia 'B' foi selecionada.")
        cadeia1_selec1_B = extrair_cadeia(arquivo_entr, cadeia1_arq1, "Saida arquivo 1 - cadeia B.csv")
        arquivo1 = ("Saida arquivo 1 - cadeia B.csv",)
        quest = input("\nDeseja extrair a segunda cadeia deste arquivo? (S/N): ").upper().strip()
        if quest == "S":
            cadeia2_selec1_A = extrair_cadeia(arquivo_entr, "A", "Saida arquivo 1 - cadeia A.csv")
            print("\nA cadeia 'A' também foi extraída.")
            arquivo1 += ("Saida arquivo 1 - cadeia A.csv",)

    
elif arquivo_entr == 2:
    arquivo_entr = "2ZFB.pdb"
    print("\nO arquivo selecionado foi 2ZFB(Hemoglobina do Periquito)")
    cadeia1_arq2 = input("\nQual a primeira cadeia a ser extraída? (opções disponíveis: A, B) ").upper().strip()
    if cadeia1_arq2 == "A":
        print("\nA cadeia 'A' foi selecionada.")
        cadeia1_selec2_A = extrair_cadeia(arquivo_entr, cadeia1_arq2, "Saida arquivo 2 - cadeia A.csv")
        arquivo2 = ("Saida arquivo 2 - cadeia A.csv",)
        quest2 = input("\nDeseja extrair a segunda cadeia deste arquivo? (S/N): ").upper().strip()
        if quest2 == "S":
            cadeia2_selec2 = extrair_cadeia(arquivo_entr, "B", "Saida arquivo 2 - cadeia B.csv")
            print ("\nA cadeia 'B' também foi extraída.")
            arquivo2 += ("Saida arquivo 2 - cadeia B.csv",)

    elif cadeia1_arq2 == "B":
        print("\nA cadeia 'B' foi selecionada.")
        cadeia1_selec2_B = extrair_cadeia(arquivo_entr, cadeia1_arq2, "Saida arquivo 2 - cadeia B.csv")
        arquivo2 = ("Saida arquivo 2 - cadeia B.csv",)
        quest2 = input("\nDeseja extrair a segunda cadeia deste arquivo? (S/N): ").upper().strip()
        if quest2 == "S":
            cadeia2_selec2 = extrair_cadeia(arquivo_entr, "A", "Saida arquivo 2 - cadeia A.csv")
            print("\nA cadeia 'A' também foi extraída.")
            arquivo2 += ("Saida arquivo 2 - cadeia A.csv",)
            
quest3 = input("\nDeseja extrair cadeias do outro arquivo de hemoglobina? (S/N): ").upper().strip()

if quest3 == "S":
    if arquivo_entr == "3A0G.pdb":
        arquivo_entr2 = "2ZFB.pdb"
        print("\nO arquivo selecionado foi 2ZFB(Hemoglobina do Periquito)")
        cadeia1_arq2 = input("\nQual a primeira cadeia a ser extraída? (opções disponíveis: A, B) ").upper().strip()
        if cadeia1_arq2 == "A":
            print("\nA cadeia 'A' foi selecionada.")
            cadeia1_selec2_A = extrair_cadeia(arquivo_entr2, cadeia1_arq2, "Saida arquivo 2 - cadeia A.csv")
            arquivo2 = ("Saida arquivo 2 - cadeia A.csv",)
            quest2 = input("\nDeseja extrair a segunda cadeia deste arquivo? (S/N): ").upper().strip()
            if quest2 == "S":
                cadeia2_selec2 = extrair_cadeia(arquivo_entr2, "B", "Saida arquivo 2 - cadeia B.csv")
                print ("\nA cadeia 'B' também foi extraída.")
                arquivo2 += ("Saida arquivo 2 - cadeia B.csv",)
        elif cadeia1_arq2 == "B":
            print("\nA cadeia 'B' foi selecionada.")
            cadeia1_selec2_B = extrair_cadeia(arquivo_entr2, cadeia1_arq2, "Saida arquivo 2 - cadeia B.csv")
            arquivo2 = ("Saida arquivo 2 - cadeia B.csv",)
            quest2 = input("\nDeseja extrair a segunda cadeia deste arquivo? (S/N): ").upper().strip()
            if quest2 == "S":
                cadeia2_selec2 = extrair_cadeia(arquivo_entr2, "A", "Saida arquivo 2 - cadeia A.csv")
                print("\nA cadeia 'A' também foi extraída.")
                arquivo2 += ("Saida arquivo 2 - cadeia A.csv",)
    elif arquivo_entr == "2ZFB.pdb":
        arquivo_entr2 = "3A0G.pdb"
        print("\nO arquivo selecionado foi 3A0G (hemoglobina do Porco da India).pdb")
        cadeia1_arq1 = input("\nQual a primeira cadeia a ser extraída? (opções disponíveis: A, B) ").upper().strip()
        if cadeia1_arq1 == "A":
            print("\nA cadeia 'A' foi selecionada.")
            cadeia1_selec1_A = extrair_cadeia(arquivo_entr2, cadeia1_arq1, "Saida arquivo 1 - cadeia A.csv")
            arquivo1 = ("Saida arquivo 1 - cadeia A.csv",)
            quest2 = input("\nDeseja extrair a segunda cadeia deste arquivo? (S/N): ").upper().strip()
            if quest2 == "S":
                cadeia2_selec1_B = extrair_cadeia(arquivo_entr2, "B", "Saida arquivo 1 - cadeia B.csv")
                print("\nA cadeia 'B' também foi extraída.")
                arquivo1 += ("Saida arquivo 1 - cadeia B.csv",)
        elif cadeia1_arq1 == "B":
            print("\nA cadeia 'B' foi selecionada.")
            cadeia1_selec1_B = extrair_cadeia(arquivo_entr2, cadeia1_arq1, "Saida arquivo 1 - cadeia B.csv")
            arquivo1 = ("Saida arquivo 1 - cadeia B.csv",)
            quest2 = input("\nDeseja extrair a segunda cadeia deste arquivo? (S/N): ").upper().strip()
            if quest2 == "S":
                cadeia2_selec1_A = extrair_cadeia(arquivo_entr2, "A", "Saida arquivo 1 - cadeia A.csv")
                print("\nA cadeia 'A' também foi extraída.")
                arquivo1 += ("Saida arquivo 1 - cadeia A.csv",)


print("Arquivos gerados:", [arquivo1, arquivo2])



# SEGUNDO PASSO DO TRABALHO, CONVERSÃO DE CODIGO DE 3 LETRAS PARA 1 LETRA E UTILIZAÇÃO DO DICIONÁRIO

amin = {  # Dicionario dos aminoacidos em códigos de 3:1 letras         
    "ALA": "A", "ARG": "R", "ASN": "N", "ASP": "D", "CYS": "C",
    "GLN": "Q", "GLU": "E", "GLY": "G", "HIS": "H", "ILE": "I",
    "LEU": "L", "LYS": "K", "MET": "M", "PHE": "F", "PRO": "P",
    "SER": "S", "THR": "T", "TRP": "W", "TYR": "Y", "VAL": "V"
}

todos_arquivos = arquivo1 + arquivo2

for caminho_arquivo in todos_arquivos:
    with open(caminho_arquivo, "r", encoding="utf-8") as arq:
        linhas = arq.readlines()

    with open(caminho_arquivo, "w", encoding="utf-8") as arq:
        arq.writelines(linhas[:2])
        
        for linha in linhas[2:]:
            am_3 = linha.strip()
            am_1 = amin.get(am_3, am_3)  
            arq.write(am_1 + "\n")
print("\nConversão de código de 3 letras para 1 letra do dicionario concluída\n")
            
# TERCEIRO PASSO DO TRABALHO, COMPARAÇÃO DAS CADEIAS DE AMINOÁCIDOS E VERIFICAÇÃO DE MATCHES

comp = input("Deseja comparar as cadeias de aminoácidos extraídas? (S/N): ").upper().strip()
while comp not in ["S", "N"]:
    print("Opção inválida. Digite S para sim ou N pra nao ")
    comp = input("Deseja comparar as cadeias de aminoácidos extraídas? (S/N): ").upper().strip()
if comp == "S":
    if len(arquivo1) == 1 and len(arquivo2) == 1:
        compr = comparacao(arquivo1[0], arquivo2[0])
        print("\nComparação dos arquivos feita")
        print(compr)
        
    elif len(arquivo1) == 2 and len(arquivo2) == 1:
        comp1 = comparacao(arquivo1[0], arquivo2[0])
        comp2 = comparacao(arquivo1[1], arquivo2[0])
        print("\nComparação dos arquivos feita")
        print(comp1)
        print(comp2)
        
    elif len(arquivo1) == 1 and len(arquivo2) == 2:
        comp1 = comparacao(arquivo1[0], arquivo2[0])
        comp2 = comparacao(arquivo1[0], arquivo2[1])
        print ("\nComparação dos arquivos feita\n")
        print(comp1)
        print(comp2)
        
    elif len(arquivo1) == 2 and len(arquivo2) == 2:
        comp1 = comparacao(arquivo1[0], arquivo2[0])
        comp2 = comparacao(arquivo1[0], arquivo2[1])
        comp3 = comparacao(arquivo1[1], arquivo2[0])
        comp4 = comparacao(arquivo1[1], arquivo2[1])

        print ("\nComparação dos arquivos feita\n")
        print(comp1)
        print(comp2)
        print(comp3)
        print(comp4)
else:
    print("\nComparação dos arquivos não realizada por falta de outro arquivo :(( \n")

# QUARTO PASSO, PORCENTAGENS

for caminho_arquivo in todos_arquivos: # Numero da porcntagem de cada amin. nos arquivos 

    with open(caminho_arquivo, "r", encoding="utf-8") as arq:
        linhas = arq.readlines()

    aminoacidos = [linha.strip() for linha in linhas[2:]]

    print(f"\nPorcentagem de aminoácidos no arquivo  '{caminho_arquivo}':")

    for aminoacido in "ARNDCEQGHILKMFPSTWYV":

        quantidade = aminoacidos.count(aminoacido)

        porcentagem = quantidade / len(aminoacidos) * 100

        print(f"{aminoacido}: {porcentagem:.2f}%", end = ";  ")
        
print ("\n\n Fim do programa :P")