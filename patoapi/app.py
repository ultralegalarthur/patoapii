from flask import Flask, render_template, request, redirect
import requests
import psycopg2

def ligar_banco():
    banco= psycopg2.connect(
        host="localhost",
        dbname="patoAPI",
        user="postgres",
        password="senai",
        port="5432"
    )
    return banco


url = "https://random-d.uk/api/v2/random"
solicitacao = requests.get(url)
dados = solicitacao.json()
imagem = dados["url"]
app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html', Titulo="API Imagens")

@app.route('/criar', methods=["POST"])
def criar():
    descricao= request.form['descricao']
    url= request.form['url']
    banco= ligar_banco()
    cursor = banco.cursor()
    cursor.execute('''INSERT INTO imagempato
                    (descricao,url) VALUES (%s,%s)''',
                   (descricao, url))
    banco.commit()
    banco.close()
    return redirect('/galeria')


@app.route('/cadastro')
def cadsatro():
    url = "https://random-d.uk/api/v2/random"
    solicitacao = requests.get(url)
    dados = solicitacao.json()
    imagem = dados["url"]
    return render_template('cadastro.html', Titulo="API Imagens - Cadastro", imagem=imagem)

@app.route('/galeria')
def galeria():
    banco= ligar_banco()
    cursor = banco.cursor()
    cursor.execute('''SELECT * FROM imagempato''')
    dados = cursor.fetchall()
    banco.close()
    return render_template('galeria.html', Titulo="API Imagens - Galeria", imagens=dados)

@app.route('/excluir/<int:id>')
def excluir(id):
    banco= ligar_banco()
    cursor = banco.cursor()
    cursor.execute('''DELETE FROM imagempato WHERE id = %s''', (id,))
    banco.commit()
    banco.close()
    return redirect('/galeria')

if __name__ == '__main__':
    app.run()
