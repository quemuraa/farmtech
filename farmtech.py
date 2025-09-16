import csv
import os

# --- Listas (Vetores) para Armazenar os Dados ---
culturas = []
areas_plantadas = []
# --- MUDANÇA: Reestruturamos os dados do insumo ---
tipos_insumo = []
quantidades_insumo = []
unidades_insumo = []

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
                
                # --- MUDANÇA: Define os detalhes do insumo com base na cultura ---
                if tipo_cultura == "Soja":
                    tipo = "Fosfato"
                    quantidade = area_ha * 200
                    unidade = "kg"
                else: # Milho
                    tipo = "Herbicida"
                    quantidade = area_ha * 5
                    unidade = "litros"
                
                # --- MUDANÇA: Adiciona os dados às novas listas ---
                culturas.append(tipo_cultura)
                areas_plantadas.append(area_ha)
                tipos_insumo.append(tipo)
                quantidades_insumo.append(quantidade)
                unidades_insumo.append(unidade)
                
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
            # --- MUDANÇA: Cabeçalho mais detalhado ---
            print("ID | Cultura | Área (ha) | Insumo    | Quantidade")
            print("-" * 60)
            for i in range(len(culturas)):
                # --- MUDANÇA: Exibe os dados das novas listas ---
                print(f"{i:<2} | {culturas[i]:<7} | {areas_plantadas[i]:<9.2f} | {tipos_insumo[i]:<9} | {quantidades_insumo[i]:.2f} {unidades_insumo[i]}")

    elif opcao == '3':
        print("\n--- Atualizar Plantação ---")
        if not culturas:
            print("Nenhuma plantação para atualizar.")
        else:
            try:
                id_atualizar = int(input("Digite o ID da plantação que deseja atualizar: "))
                
                if 0 <= id_atualizar < len(culturas):
                    print(f"Atualizando a plantação de {culturas[id_atualizar]} (ID: {id_atualizar}).")
                    comprimento = float(input("Digite o NOVO comprimento (em metros): "))
                    largura = float(input("Digite a NOVA largura (em metros): "))

                    nova_area_ha = (comprimento * largura) / 10000.0
                    
                    # --- MUDANÇA: Recalcula apenas a quantidade do insumo ---
                    if culturas[id_atualizar] == "Soja":
                        nova_quantidade = nova_area_ha * 200
                    else: # Milho
                        nova_quantidade = nova_area_ha * 5

                    areas_plantadas[id_atualizar] = nova_area_ha
                    quantidades_insumo[id_atualizar] = nova_quantidade

                    print("Plantação atualizada com sucesso!")
                else:
                    print("ID inválido.")
            except ValueError:
                print("Erro: O ID e as medidas devem ser números.")

    elif opcao == '4':
        print("\n--- Deletar Plantação ---")
        if not culturas:
            print("Nenhuma plantação para deletar.")
        else:
            try:
                id_deletar = int(input("Digite o ID da plantação que deseja deletar: "))

                if 0 <= id_deletar < len(culturas):
                    cultura_removida = culturas[id_deletar]
                    confirmacao = input(f"Tem certeza que deseja deletar a plantação de {cultura_removida} (ID: {id_deletar})? (s/n): ").lower()
                    
                    if confirmacao == 's':
                        # --- MUDANÇA: Remove de TODAS as listas para manter a consistência ---
                        culturas.pop(id_deletar)
                        areas_plantadas.pop(id_deletar)
                        tipos_insumo.pop(id_deletar)
                        quantidades_insumo.pop(id_deletar)
                        unidades_insumo.pop(id_deletar)
                        print("Plantação deletada com sucesso.")
                    else:
                        print("Operação cancelada.")
                else:
                    print("ID inválido.")
            except ValueError:
                print("Erro: O ID deve ser um número.")

    elif opcao == '5':
        if not culturas:
            print("Nenhum dado para salvar.")
        else:
            try:
                nome_arquivo = 'dados_fazenda.csv'
                with open(r'c:\Users\quemu\Downloads\farmtech\dados_fazenda.csv', 'w', newline='', encoding='utf-8') as arquivo_csv:
                    escritor = csv.writer(arquivo_csv)
                    # --- MUDANÇA: Cabeçalho do CSV mais completo ---
                    escritor.writerow(['Cultura', 'Area_ha', 'Tipo_Insumo', 'Quantidade_Insumo', 'Unidade'])
                    
                    for i in range(len(culturas)):
                        # --- MUDANÇA: Escreve a linha completa no CSV ---
                        escritor.writerow([culturas[i], areas_plantadas[i], tipos_insumo[i], quantidades_insumo[i], unidades_insumo[i]])
                
                print(f"Dados salvos com sucesso no arquivo '{nome_arquivo}'.")
            
            except Exception as e:
                print(f"--- ERRO: Não foi possível salvar o arquivo. Motivo: {e}")
        
        print("Saindo do sistema...")
        break

    elif opcao == '6':
        print("Saindo sem salvar...")
        break
    
    else:
        print("Opção inválida.")