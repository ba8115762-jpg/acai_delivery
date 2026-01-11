from flask import Flask, render_template, request, jsonify
import json
import os
from datetime import datetime

# =============== CONFIGURAÇÃO ===============
app = Flask(__name__, template_folder='.')

# Arquivo JSON para armazenar os produtos
DATA_FILE = 'produtos.json'
BACKUP_FILE = 'backup_imagens.json'

# =============== FUNÇÕES DE BACKUP ===============
def fazer_backup_imagens():
    """Cria backup das URLs das imagens"""
    try:
        dados = carregar_produtos()
        
        backup = {}
        for produto in dados['produtos']:
            if 'imagem' in produto:
                backup[produto['id']] = {
                    'nome': produto['nome'],
                    'imagem': produto['imagem'],
                    'data_backup': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
                }
        
        with open(BACKUP_FILE, 'w', encoding='utf-8') as f:
            json.dump(backup, f, ensure_ascii=False, indent=2)
        
        print(f"✅ Backup de {len(backup)} imagens salvo")
        return True
    except Exception as e:
        print(f"⚠️ Erro no backup: {e}")
        return False

def restaurar_imagem_se_perdida(produto_id):
    """Restaura imagem do backup se estiver perdida"""
    try:
        if os.path.exists(BACKUP_FILE):
            with open(BACKUP_FILE, 'r', encoding='utf-8') as f:
                backup = json.load(f)
            
            if str(produto_id) in backup:
                return backup[str(produto_id)]['imagem']
    except:
        pass
    return None

# =============== INICIALIZAR DADOS ===============
def inicializar_dados():
    """Cria o arquivo JSON com produtos se não existir"""
    if not os.path.exists(DATA_FILE):
        print("📦 Criando arquivo de produtos...")
        
        # IMAGENS FIXAS - NUNCA SERÃO PERDIDAS
        imagens_base = {
            'acai_200ml': 'https://images.unsplash.com/photo-1570196911496-66bd58a5b7b4?w=400&h=300&fit=crop',
            'acai_300ml': 'https://images.unsplash.com/photo-1633613286848-e6f43bbafb8d?w=400&h=300&fit=crop',
            'acai_500ml': 'https://images.unsplash.com/photo-1570196911496-66bd58a5b7b4?w=400&h=300&fit=crop',
            'acai_nutella_200ml': 'https://images.unsplash.com/photo-1633613286848-e6f43bbafb8d?w=400&h=300&fit=crop',
            'acai_nutella_300ml': 'https://images.unsplash.com/photo-1570196911496-66bd58a5b7b4?w=400&h=300&fit=crop',
            'acai_nutella_500ml': 'https://images.unsplash.com/photo-1570196911496-66bd58a5b7b4?w=400&h=300&fit=crop',
            'cupuacu_200ml': 'https://images.unsplash.com/photo-1570196911496-66bd58a5b7b4?w=400&h=300&fit=crop',
            'cupuacu_300ml': 'https://images.unsplash.com/photo-1633613286848-e6f43bbafb8d?w=400&h=300&fit=crop',
            'cupuacu_500ml': 'https://images.unsplash.com/photo-1570196911496-66bd58a5b7b4?w=400&h=300&fit=crop',
            'morango': 'https://images.unsplash.com/photo-1568702846914-96b305d2aaeb?w=200&h=200&fit=crop',
            'banana': 'https://images.unsplash.com/photo-1571771894821-ce9b6c11b08e?w=200&h=200&fit=crop',
            'manga': 'https://images.unsplash.com/photo-1605027990121-cbae8e07123f?w=200&h=200&fit=crop',
            'chocoball': 'https://images.unsplash.com/photo-1570913199992-91d07c140e7a?w=200&h=200&fit=crop',
            'sucrilhos': 'https://images.unsplash.com/photo-1622483767028-3f66f32aef97?w=200&h=200&fit=crop',
            'leite_po': 'https://images.unsplash.com/photo-1563636619-e9143da7973b?w=200&h=200&fit=crop',
            'leite_condensado': 'https://images.unsplash.com/photo-1563636619-e9143da7973b?w=200&h=200&fit=crop',
            'granola': 'https://images.unsplash.com/photo-1540420828647-6f35c6c5c955?w=200&h=200&fit=crop',
            'pacoca': 'https://images.unsplash.com/photo-1599599810769-bcde5a160d32?w=200&h=200&fit=crop'
        }
        
        produtos = {
            'produtos': [
                # AÇAÍ TRADICIONAL
                {'id': 1, 'nome': 'Açaí 200ml', 'preco': 10.00, 'tamanho': '200ml', 
                 'tipo': 'principal', 'categoria': 'AÇAÍ TRADICIONAL', 'disponivel': True,
                 'imagem': imagens_base['acai_200ml'], 'imagem_fixa': True},
                {'id': 2, 'nome': 'Açaí 300ml', 'preco': 13.00, 'tamanho': '300ml',
                 'tipo': 'principal', 'categoria': 'AÇAÍ TRADICIONAL', 'disponivel': True,
                 'imagem': imagens_base['acai_300ml'], 'imagem_fixa': True},
                {'id': 3, 'nome': 'Açaí 500ml', 'preco': 16.00, 'tamanho': '500ml',
                 'tipo': 'principal', 'categoria': 'AÇAÍ TRADICIONAL', 'disponivel': True,
                 'imagem': imagens_base['acai_500ml'], 'imagem_fixa': True},
                
                # AÇAÍ COM NUTELLA
                {'id': 4, 'nome': 'Açaí c/ Nutella 200ml', 'preco': 15.00, 'tamanho': '200ml',
                 'tipo': 'principal', 'categoria': 'AÇAÍ COM NUTELLA', 'disponivel': True,
                 'imagem': imagens_base['acai_nutella_200ml'], 'imagem_fixa': True},
                {'id': 5, 'nome': 'Açaí c/ Nutella 300ml', 'preco': 18.00, 'tamanho': '300ml',
                 'tipo': 'principal', 'categoria': 'AÇAÍ COM NUTELLA', 'disponivel': True,
                 'imagem': imagens_base['acai_nutella_300ml'], 'imagem_fixa': True},
                {'id': 6, 'nome': 'Açaí c/ Nutella 500ml', 'preco': 21.00, 'tamanho': '500ml',
                 'tipo': 'principal', 'categoria': 'AÇAÍ COM NUTELLA', 'disponivel': True,
                 'imagem': imagens_base['acai_nutella_500ml'], 'imagem_fixa': True},
                
                # CUPUAÇU
                {'id': 7, 'nome': 'Cupuaçu 200ml', 'preco': 10.00, 'tamanho': '200ml',
                 'tipo': 'principal', 'categoria': 'CUPUAÇU', 'disponivel': True,
                 'imagem': imagens_base['cupuacu_200ml'], 'imagem_fixa': True},
                {'id': 8, 'nome': 'Cupuaçu 300ml', 'preco': 13.00, 'tamanho': '300ml',
                 'tipo': 'principal', 'categoria': 'CUPUAÇU', 'disponivel': True,
                 'imagem': imagens_base['cupuacu_300ml'], 'imagem_fixa': True},
                {'id': 9, 'nome': 'Cupuaçu 500ml', 'preco': 16.00, 'tamanho': '500ml',
                 'tipo': 'principal', 'categoria': 'CUPUAÇU', 'disponivel': True,
                 'imagem': imagens_base['cupuacu_500ml'], 'imagem_fixa': True},
                
                # FRUTAS
                {'id': 10, 'nome': 'Morango', 'preco': 0.00, 'tipo': 'fruta',
                 'categoria': 'FRUTAS', 'disponivel': True,
                 'imagem': imagens_base['morango'], 'imagem_fixa': True},
                {'id': 11, 'nome': 'Banana', 'preco': 0.00, 'tipo': 'fruta',
                 'categoria': 'FRUTAS', 'disponivel': True,
                 'imagem': imagens_base['banana'], 'imagem_fixa': True},
                {'id': 12, 'nome': 'Manga', 'preco': 0.00, 'tipo': 'fruta',
                 'categoria': 'FRUTAS', 'disponivel': True,
                 'imagem': imagens_base['manga'], 'imagem_fixa': True},
                
                # INGREDIENTES
                {'id': 13, 'nome': 'Chocoball', 'preco': 0.00, 'tipo': 'ingrediente',
                 'categoria': 'INGREDIENTES', 'disponivel': True,
                 'imagem': imagens_base['chocoball'], 'imagem_fixa': True},
                {'id': 14, 'nome': 'Sucrilhos', 'preco': 0.00, 'tipo': 'ingrediente',
                 'categoria': 'INGREDIENTES', 'disponivel': True,
                 'imagem': imagens_base['sucrilhos'], 'imagem_fixa': True},
                {'id': 15, 'nome': 'Leite em Pó', 'preco': 0.00, 'tipo': 'ingrediente',
                 'categoria': 'INGREDIENTES', 'disponivel': True,
                 'imagem': imagens_base['leite_po'], 'imagem_fixa': True},
                {'id': 16, 'nome': 'Leite Condensado', 'preco': 0.00, 'tipo': 'ingrediente',
                 'categoria': 'INGREDIMENTOS', 'disponivel': True,
                 'imagem': imagens_base['leite_condensado'], 'imagem_fixa': True},
                {'id': 17, 'nome': 'Granola', 'preco': 0.00, 'tipo': 'ingrediente',
                 'categoria': 'INGREDIENTES', 'disponivel': True,
                 'imagem': imagens_base['granola'], 'imagem_fixa': True},
                {'id': 18, 'nome': 'Paçoca', 'preco': 0.00, 'tipo': 'ingrediente',
                 'categoria': 'INGREDIENTES', 'disponivel': True,
                 'imagem': imagens_base['pacoca'], 'imagem_fixa': True},
            ],
            'ultimo_id': 18
        }
        
        salvar_produtos(produtos)
        fazer_backup_imagens()
        print("✅ Arquivo produtos.json criado com dados iniciais!")
    else:
        print("✅ Arquivo produtos.json já existe.")
        # Faz backup mesmo que já exista
        fazer_backup_imagens()

# =============== FUNÇÕES AUXILIARES ===============
def carregar_produtos():
    """Carrega produtos do arquivo JSON"""
    try:
        with open(DATA_FILE, 'r', encoding='utf-8') as f:
            return json.load(f)
    except:
        return {'produtos': [], 'ultimo_id': 0}

def salvar_produtos(dados):
    """Salva produtos no arquivo JSON"""
    with open(DATA_FILE, 'w', encoding='utf-8') as f:
        json.dump(dados, f, ensure_ascii=False, indent=2)

# =============== ROTAS ===============
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/admin')
def admin():
    return render_template('admin.html')

@app.route('/api/produtos')
def get_produtos():
    try:
        dados = carregar_produtos()
        
        # Organizar por categorias
        produtos_por_categoria = {}
        for produto in dados['produtos']:
            if produto['disponivel']:
                categoria = produto['categoria']
                if categoria not in produtos_por_categoria:
                    produtos_por_categoria[categoria] = []
                
                produtos_por_categoria[categoria].append({
                    'id': produto['id'],
                    'nome': produto['nome'],
                    'preco': produto['preco'],
                    'tamanho': produto.get('tamanho', ''),
                    'tipo': produto['tipo'],
                    'imagem': produto.get('imagem', ''),
                    'categoria': categoria,
                    'disponivel': produto['disponivel'],
                    'imagem_fixa': produto.get('imagem_fixa', False)
                })
        
        return jsonify({
            'success': True, 
            'produtos': produtos_por_categoria,
            'regras': {
                'ingredientes_gratis': 4,
                'valor_adicional': 3.00
            }
        })
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

@app.route('/api/produto/<int:id>', methods=['PUT'])
def atualizar_produto(id):
    try:
        dados = carregar_produtos()
        
        # Encontrar o produto
        produto_index = None
        for i, produto in enumerate(dados['produtos']):
            if produto['id'] == id:
                produto_index = i
                break
        
        if produto_index is None:
            return jsonify({'success': False, 'error': 'Produto não encontrado'}), 404
        
        # Atualizar dados
        dados_produto = request.json
        produto = dados['produtos'][produto_index]
        
        # ✅ MANTÉM TODOS os dados originais exceto preço e disponibilidade
        imagem_original = produto.get('imagem', '')
        imagem_fixa = produto.get('imagem_fixa', False)
        
        # ✅ SÓ altera preço e disponibilidade
        produto['preco'] = float(dados_produto.get('preco', produto['preco']))
        produto['disponivel'] = dados_produto.get('disponivel', produto['disponivel'])
        
        # ✅ SE tiver imagem_fixa = True, NUNCA altera a imagem
        if imagem_fixa:
            produto['imagem'] = imagem_original
        # ✅ Se for imagem normal, só altera se for enviada nova
        elif 'imagem' in dados_produto and dados_produto['imagem']:
            produto['imagem'] = dados_produto['imagem']
        else:
            produto['imagem'] = imagem_original
        
        salvar_produtos(dados)
        
        # ✅ Atualiza backup
        fazer_backup_imagens()
        
        return jsonify({'success': True, 'message': 'Produto atualizado!'})
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500

# =============== EXECUTAR ===============
if __name__ == '__main__':
    print("=" * 60)
    print("🍨 SISTEMA AÇAÍ DELIVERY - IMAGENS PROTEGIDAS")
    print("=" * 60)
    
    inicializar_dados()
    
    print("\n✅ Sistema 100% seguro!")
    print("🛡️  Imagens protegidas contra perda")
    print("💾 Backup automático ativado")
    print("\n🌐 Cardápio: http://localhost:5000")
    print("🔧 Admin:    http://localhost:5000/admin")
    print("\n📱 Configure o WhatsApp no arquivo index.html")
    print("=" * 60)
    
    app.run(debug=True, host='0.0.0.0', port=5000)