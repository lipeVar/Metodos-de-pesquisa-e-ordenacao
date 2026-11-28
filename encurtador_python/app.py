#Se rodar o projeto em um pc que não tem o Flask, o próprio script baixa e instala a biblioteca
import os
import subprocess
import sys
import webbrowser
from threading import Timer

try:
    from flask import Flask, render_template, request, redirect
except ImportError:
    print("Instalando flask automaticamente")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "flask"])
    except subprocess.CalledProcessError:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "--break-system-packages", "flask"])
    from flask import Flask, render_template, request, redirect

from model.tabela_hash import TabelaHash
from controller.encurtador import Encurtador
from utilidades.validador_url import ValidadorUrl


diretorio_base = os.path.dirname(os.path.abspath(__file__))
pasta_templates = os.path.join(diretorio_base, "templates")
app = Flask(__name__)

#Instancia global da tabela hash
meus_links = TabelaHash()

@app.route("/", methods=["GET", "POST"])
def index():
    erro = None
    link_encurtado = None
    link_digitado = ""

    if request.method == "POST":
        link_digitado = request.form.get("link_original", "")

        if not ValidadorUrl.link_valido(link_digitado):
            erro = "Verifique link informado. Digite endereço valido"
        else:
            link_encurtado = Encurtador.encurtador(link_digitado, meus_links, request.host_url) #request pega "http://127.0.0"
            link_digitado = "" #limpa o campo apos gerar

    #monta a lista invertida para mostrar os mais recentes no topo da tabela
    historico = [
        {
            "hash": chave,
            "curto": f"{request.host_url}{chave}",
            "original": valor
        }
        for chave, valor in reversed(list(meus_links.links.items()))
    ]

    return render_template(
        "index.html",
        erro=erro,
        link_encurtado=link_encurtado,
        link_digitado=link_digitado,
        historico=historico
    )

@app.route("/<hash_codigo>")
def redirecionar(hash_codigo):
    # Evita erro quando o navegador busca o ícone da aba automaticamente
    if hash_codigo == "favicon.ico":
        return "", 404

    url_original = Encurtador.buscar_hash(hash_codigo, meus_links)
    if url_original:
        return redirect(url_original)
    
    return "<h1>Link encurtado não encontrado na Tabela Hash!</h1><a href='/'>Voltar</a>", 404

def abrir_navegador():
    webbrowser.open_new("http://127.0.0.1:5000")

if __name__ == "__main__":
    # Abre o navegador automaticamente 1 segundo após iniciar o servidor
    Timer(1, abrir_navegador).start()
    app.run(debug=False, port=5000) 