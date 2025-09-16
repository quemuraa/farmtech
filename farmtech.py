import csv
import os

# --- DEFINIÇÃO DO CAMINHO DO ARQUIVO ---
# Usando o caminho absoluto que você pediu, para não haver erros.
caminho_arquivo = r'c:\Users\quemu\Downloads\farmtech\dados_fazenda.csv'

# --- Listas (Vetores) para Armazenar os Dados ---
culturas = []
areas_plantadas = []
tipos_insumo = []
quantidades_insumo = []
unidades_insumo = []

# --- NOVA FUNÇÃO: Carregar dados do CSV no início ---
def carregar_dados_iniciais():
    # Verifica se o arquivo de dados já existe no caminho especificado
    if os.path.exists(caminho_arquivo):
        try:
            with open(caminho_arquivo, 'r', newline='', encoding='utf-8') as arquivo_csv:
                leitor_csv = csv.reader(arquivo_csv)
                
                # Pula a primeira linha (o cabeçalho)
                header = next(leitor_csv, None)
                
                # Itera sobre cada linha de dados no arquivo
                for linha in leitor_csv:
                    # Carrega os dados nas nossas listas, convertendo os números para float
                    culturas.append(linha[0])
                    areas_plantadas.append(float(linha[1]))
                    tipos_insumo.append(linha[2])
                    quantidades_insumo.append(float(linha[3]))
                    unidades_insumo.append(linha[4])
            
            print(f"Dados da sessão anterior carregados com sucesso de '{os.path.basename(caminho_arquivo)}'.")
        except Exception as e:
            print(f"Erro ao tentar carregar dados existentes: {e}")
            print("Iniciando com uma nova sessão.")
# --- FIM DA NOVA FUNÇÃO ---


# --- EXECUÇÃO PRINCIPAL ---

# <--- MUDANÇA: Chama a função para carregar os dados antes de qualquer outra coisa
carregar_dados_iniciais()

# --- Loop Principal (Menu) ---
while True:
    print("\n--- Menu FarmTech Solutions ---")
    print("1. Adicionar nova plantação")
    print("2. Ver plantações cadastradas")
    print("3. Atualizar dados de uma plantação")
    print("4. Deletar uma plantação")
    print("5. Salvar dados e sair")
    print("6. Sair sem salvar")

    opcao = input("Escolha uma opção: ")

    if opcao == '1':
        print("\n--- Adicionar Nova Plantação ---")
        tipo_cultura = input("Digite o tipo de cultura (Soja ou Milho): ").capitalize()
        if tipo_cultura == "Soja" or tipo_cultura == "Milho":
            try:
                comprimento = float(input("Digite o comprimento do terreno (em metros): "))
                largura = float(input("Digite a largura do terreno (em metros): "))
                area_ha = (comprimento * largura) / 10000.0
                if tipo_cultura == "Soja":
                    tipo = "Fosfato"; quantidade = area_ha * 200; unidade = "kg"
                else:
                    tipo = "Herbicida"; quantidade = area_ha * 5; unidade = "litros"
                culturas.append(tipo_cultura); areas_plantadas.append(area_ha); tipos_insumo.append(tipo); quantidades_insumo.append(quantidade); unidades_insumo.append(unidade)
                print(f"\nPlantação de {tipo_cultura} cadastrada com sucesso!")
            except ValueError:
                print("Erro: As medidas do terreno devem ser números.")
        else:
            print("Cultura inválida. Por favor, escolha entre Soja ou Milho.")

    elif opcao == '2':
        print("\n--- Plantações Cadastradas ---")
        if not culturas:
            print("Nenhuma plantação cadastrada no sistema.")
        else:
            print("ID | Cultura | Área (ha) | Insumo    | Quantidade")
            print("-" * 60)
            for i in range(len(culturas)):
                print(f"{i:<2} | {culturas[i]:<7} | {areas_plantadas[i]:<9.2f} | {tipos_insumo[i]:<9} | {quantidades_insumo[i]:.2f} {unidades_insumo[i]}")

    elif opcao == '3':
        print("\n--- Atualizar Plantação ---")
        if not culturas: print("Nenhuma plantação para atualizar.")
        else:
            try:
                id_atualizar = int(input("Digite o ID da plantação que deseja atualizar: "))
                if 0 <= id_atualizar < len(culturas):
                    comprimento = float(input("Digite o NOVO comprimento (em metros): "))
                    largura = float(input("Digite a NOVA largura (em metros): "))
                    nova_area_ha = (comprimento * largura) / 10000.0
                    nova_quantidade = nova_area_ha * 200 if culturas[id_atualizar] == "Soja" else nova_area_ha * 5
                    areas_plantadas[id_atualizar] = nova_area_ha
                    quantidades_insumo[id_atualizar] = nova_quantidade
                    print("Plantação atualizada com sucesso!")
                else: print("ID inválido.")
            except ValueError: print("Erro: O ID e as medidas devem ser números.")

    elif opcao == '4':
        print("\n--- Deletar Plantação ---")
        if not culturas: print("Nenhuma plantação para deletar.")
        else:
            try:
                id_deletar = int(input("Digite o ID da plantação que deseja deletar: "))
                if 0 <= id_deletar < len(culturas):
                    cultura_removida = culturas[id_deletar]
                    confirmacao = input(f"Tem certeza que deseja deletar a plantação de {cultura_removida} (ID: {id_deletar})? (s/n): ").lower()
                    if confirmacao == 's':
                        culturas.pop(id_deletar); areas_plantadas.pop(id_deletar); tipos_insumo.pop(id_deletar); quantidades_insumo.pop(id_deletar); unidades_insumo.pop(id_deletar)
                        print("Plantação deletada com sucesso.")
                    else: print("Operação cancelada.")
                else: print("ID inválido.")
            except ValueError: print("Erro: O ID deve ser um número.")

    elif opcao == '5':
        if not culturas: print("Nenhum dado para salvar.")
        else:
            try:
                with open(caminho_arquivo, 'w', newline='', encoding='utf-8') as arquivo_csv:
                    escritor = csv.writer(arquivo_csv)
                    escritor.writerow(['Cultura', 'Area_ha', 'Tipo_Insumo', 'Quantidade_Insumo', 'Unidade'])
                    for i in range(len(culturas)):
                        escritor.writerow([culturas[i], areas_plantadas[i], tipos_insumo[i], quantidades_insumo[i], unidades_insumo[i]])
                print(f"Dados salvos com sucesso no arquivo '{os.path.basename(caminho_arquivo)}'.")
            except Exception as e:
                print(f"--- ERRO: Não foi possível salvar o arquivo. Motivo: {e}")
        print("Saindo do sistema...")
        break

    elif opcao == '6':
        print("Saindo sem salvar...")
        break
    
    else:
        print("Opção inválida.")