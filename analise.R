dados <- read.csv("dados.csv")
cat("Média:", mean(dados$valor), "\n")
barplot(dados$valor, names.arg=dados$nome, main="Valores por Mês")