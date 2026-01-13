from dataclasses import replace
import os
import csv
import json 


print("Informe o endereço dos arquivos a serem lidos e transformados em json")

input = input()

os.listdir(input)

def ler_csv(file, endereco):
    #validar se endereço tem "/" no final
    if not endereco.endswith("/"):
        endereco += "/"

    #print(endereco + file)
    with open(endereco + file, 'r') as arquivo:
        leitor_csv = csv.reader(arquivo, delimiter=',')
        nomeLocal = file.split(" ")[2].split(".")[0].upper()
        dataFatura = file.split(" ")[0] + " " + file.split(" ")[1].replace(";", ":")
        categoriaCompra = "Supermercado"

        fileJson = {
            "local_fatura": nomeLocal,
            "data_fatura": dataFatura,
            "categoria_compra": categoriaCompra,
            "lancamentos": []
        }

        lancamentos = []
        for linha in leitor_csv:
            if linha[0].split(";")[0] != '':
                if linha[0].split(";")[0] == 'Artigo':
                    continue
                else:
                    if linha[0].split(",")[0] == 'Desconto':
                        fileJson["desconto"] = str(linha[3]) 
                    else:
                        if linha[0].split(",")[0] == 'Total':
                            fileJson["vlr_total_nota"] = str(linha[3])
                        else:
                            lancamentos.append({
                                "Artigo": linha[0],
                                "qtd": linha[1],
                                "Vlr_unit": linha[2],
                                "Valor": linha[3],
                                "Tag": linha[4],
                                "Observação": linha[5]
                            })

        fileJson["lancamentos"] = lancamentos
        
        return fileJson

def escrever_json(file, ficheiro, endereco):
    from pathlib import Path

    #validar se endereço tem "/" no final
    if not endereco.endswith("/"):
        endereco += "/"

    p = Path(file)
    new_file = p.with_suffix('.json')

    with open(new_file, "w") as arquivo:
        json.dump(ficheiro, arquivo, indent=4, ensure_ascii=False)



counter = 0
for file in os.listdir(input):
    if file.endswith(".csv"):
        ficheiro = ler_csv(file, input)
        escrever_json(file, ficheiro, input)
        counter += 1
    
print("Total de arquivos: " + str(counter))


