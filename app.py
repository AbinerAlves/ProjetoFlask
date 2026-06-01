# Importa o flask -isso
from flask import Flask, render_template

#Cria a aplicação Flask - isso monta o site
app = Flask(__name__)

#Rota - define o que acontece quando alguém acessa o site
#0 '/' significa a página principal do site (ex: http://localhost:5000/)
@app.route('/')
def pagina_inicial():
    # Criação de duas variáveis para enviar o HTML
    texto_para_html = "Esta mensagem veio do Pintudo!"
    minha_lista = ["Maça", "Banana", "Mimosa", "Laranja"]

    #render_template procura o arquivo dentro da pasta 'templates'
    #Os parâmetros após a vírgula são enviados para o HTML
    return render_template('index.html', mensagem=texto_para_html, lista_exemplo=minha_lista)

#Este bloco só executa se rodarmos este arquivo diretamente

if __name__ == '__main__':
    #debug=True significa: Atualiza automaticamente quando salvamos
    #hots='0.0.0.0' permite acesso a rede local (opcional)
    #port=5000 é a porta padrão do Flask
    app.run(debug=True, host='0.0.0.0', port=5000)