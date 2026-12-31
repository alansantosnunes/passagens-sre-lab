# Imagem base: Python enxuto (slim), menor e com menos superfície de ataque
FROM python:3.13-slim
# Pasta de trabalho dentro do container
WORKDIR /app
# Copia só o código da aplicação para dentro da imagem
COPY main.py .
# Documenta a porta usada (não publica sozinho; o -p do docker run é que publica)
EXPOSE 8080
# Comando que roda quando o container inicia
CMD ["python", "main.py"]
