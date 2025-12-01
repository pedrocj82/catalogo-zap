from flask import Flask, render_template, request, redirect, url_for
import json
import os

app = Flask(__name__)

# Configurações
WHATSAPP_LOJA = "5521999999999"
ARQUIVO_DADOS = 'produtos.json'

def carregar_produtos():
    if not os.path.exists(ARQUIVO_DADOS):
        return [] # Retorna lista vazia se arquivo não existir
    with open(ARQUIVO_DADOS, 'r', encoding='utf-8') as f:
        return json.load(f)

def salvar_produtos(lista_produtos):
    with open(ARQUIVO_DADOS, 'w', encoding='utf-8') as f:
        json.dump(lista_produtos, f, indent=4, ensure_ascii=False)

# --- ROTA DO CLIENTE (Manteve igual) ---
@app.route('/')
def index():
    produtos = carregar_produtos()
    return render_template('index.html', produtos=produtos, zap_loja=WHATSAPP_LOJA)

# --- ROTAS DA ÁREA ADMINISTRATIVA (Novas) ---

@app.route('/admin')
def admin():
    produtos = carregar_produtos()
    return render_template('admin.html', produtos=produtos)

@app.route('/admin/adicionar', methods=['POST'])
def adicionar_produto():
    produtos = carregar_produtos()
    
    # Pega dados do formulário
    nome = request.form.get('nome')
    preco = float(request.form.get('preco'))
    img = request.form.get('img')
    
    # Gera ID novo (Pega o maior ID + 1)
    novo_id = 1
    if produtos:
        novo_id = max(item['id'] for item in produtos) + 1
    
    novo_produto = {
        "id": novo_id,
        "nome": nome,
        "preco": preco,
        "img": img
    }
    
    produtos.append(novo_produto)
    salvar_produtos(produtos)
    
    return redirect(url_for('admin'))

@app.route('/admin/deletar/<int:id_produto>')
def deletar_produto(id_produto):
    produtos = carregar_produtos()
    
    # Recria a lista mantendo apenas quem NÃO tem aquele ID
    produtos = [p for p in produtos if p['id'] != id_produto]
    
    salvar_produtos(produtos)
    return redirect(url_for('admin'))

if __name__ == '__main__':
    app.run(debug=True)