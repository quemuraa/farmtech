# Instalar o pacote 'dplyr' se ele ainda não estiver instalado.
# Você só precisa fazer isso uma vez. Remova o '#' da linha abaixo para executar.
# install.packages("dplyr")

# Carrega o pacote para manipulação de dados
library(dplyr)

# 1. Ler os dados do nosso novo CSV
dados <- read.csv("c:/Users/quemu/Downloads/farmtech/dados_fazenda.csv")

# 2. Mostrar a tabela completa
cat("--- Dados Carregados do CSV ---\n")
print(dados)

# 3. Calcular as estatísticas da área (como antes)
media_area <- mean(dados$Area_ha)
desvio_padrao_area <- sd(dados$Area_ha)

cat("\n--- Análise da Área Plantada ---\n")
print(paste("Média das Áreas:", round(media_area, 2), "hectares"))
print(paste("Desvio Padrão das Áreas:", round(desvio_padrao_area, 2), "hectares"))

# 4. BÔNUS: Calcular o total gasto de cada insumo
cat("\n--- Resumo de Insumos Utilizados ---\n")

resumo_insumos <- dados %>%
  group_by(Tipo_Insumo, Unidade) %>%
  summarise(Total_Gasto = sum(Quantidade_Insumo), .groups = 'drop')

print(resumo_insumos)