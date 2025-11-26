import os

pasta = r"C:\Users\wandersoncop\Desktop\WD\ARQ_GITHUB\juntar_arqs_txt\arqs_para_merge"
arquivo_final = r"C:\Users\wandersoncop\Desktop\WD\ARQ_GITHUB\juntar_arqs_txt\merge\arquivo_final"

total_linhas = 0

with open(arquivo_final,"w",encoding="utf-8")as final:
    for nome_arquivo in os.listdir(pasta):
        if nome_arquivo.endswith(".txt") and nome_arquivo != "resuntado_final.txt":
            caminho = os.path.join(pasta, nome_arquivo)

            with open(caminho,"r",encoding="utf-8") as f:
                for linha in f:
                    final.write(linha)
                    total_linhas +=1
                final.write("\n")   
print('Merge concluido')                  
print('Total de registros: ',total_linhas)

