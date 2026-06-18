from flask import Flask, render_template, request, jsonify, session, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime, timedelta
import os
import secrets
from dotenv import load_dotenv

load_dotenv()

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///bolao.db'
app.config['SECRET_KEY'] = secrets.token_hex(32)
app.config['PERMANENT_SESSION_LIFETIME'] = timedelta(days=7)

db = SQLAlchemy(app)

# ==================== MODELOS ====================

class Usuario(db.Model):
    __tablename__ = 'usuario'
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    senha = db.Column(db.String(255), nullable=False)
    criado_em = db.Column(db.DateTime, default=datetime.utcnow)
    
    palpites = db.relationship('Palpite', backref='usuario', lazy=True, cascade='all, delete-orphan')
    
    def __repr__(self):
        return f'<Usuario {self.username}>'

class Jogo(db.Model):
    __tablename__ = 'jogo'
    
    id = db.Column(db.Integer, primary_key=True)
    numero = db.Column(db.Integer, unique=True, nullable=False)
    time1 = db.Column(db.String(100), nullable=False)
    time2 = db.Column(db.String(100), nullable=False)
    resultado = db.Column(db.String(10), default=None)  # '1', '2', 'X' ou None
    placar = db.Column(db.String(10), default=None)  # '2-1', '0-0', etc
    gols_time1 = db.Column(db.Integer, default=None)
    gols_time2 = db.Column(db.Integer, default=None)
    data_jogo = db.Column(db.DateTime, nullable=False)
    criado_em = db.Column(db.DateTime, default=datetime.utcnow)
    
    palpites = db.relationship('Palpite', backref='jogo', lazy=True, cascade='all, delete-orphan')
    
    def __repr__(self):
        return f'<Jogo {self.numero}: {self.time1} vs {self.time2}>'

class Palpite(db.Model):
    __tablename__ = 'palpite'
    
    id = db.Column(db.Integer, primary_key=True)
    usuario_id = db.Column(db.Integer, db.ForeignKey('usuario.id'), nullable=False)
    jogo_id = db.Column(db.Integer, db.ForeignKey('jogo.id'), nullable=False)
    resultado = db.Column(db.String(10), nullable=False)  # '1', '2', 'X'
    placar_chute = db.Column(db.String(10), default=None)  # '2-1', '0-0', etc
    pontos = db.Column(db.Integer, default=0)  # Pontos conquistados
    acertou = db.Column(db.Boolean, default=False)
    criado_em = db.Column(db.DateTime, default=datetime.utcnow)
    atualizado_em = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    __table_args__ = (db.UniqueConstraint('usuario_id', 'jogo_id', name='uq_usuario_jogo'),)
    
    def calcular_pontos(self, resultado_real, placar_real):
        """
        Calcula pontos baseado no tipo de acerto:
        - Placar exato (ex: 2-1): 3 pontos
        - Apenas vencedor correto (ex: chutou 2-1 mas foi 2-0): 1 ponto
        - Erro: 0 pontos
        """
        if not resultado_real:
            self.pontos = 0
            return
        
        # Verifica se acertou o resultado (1, X ou 2)
        acertou_resultado = self.resultado == resultado_real
        
        if not acertou_resultado:
            self.pontos = 0
            return
        
        # Se tem placar exato, verifica se acertou
        if placar_real and self.placar_chute:
            if self.placar_chute == placar_real:
                self.pontos = 3  # Placar exato
            else:
                self.pontos = 1  # Só o resultado (vencedor)
        else:
            self.pontos = 1  # Só o resultado
        
        self.acertou = True
    
    def __repr__(self):
        return f'<Palpite user={self.usuario_id} jogo={self.jogo_id} resultado={self.resultado} pontos={self.pontos}>'

# ==================== ROTAS DE AUTENTICAÇÃO ====================

@app.route('/registrar', methods=['GET', 'POST'])
def registrar():
    """Registra novo usuário"""
    if request.method == 'POST':
        data = request.get_json()
        username = data.get('username', '').strip()
        senha = data.get('senha', '').strip()
        
        # Validação
        if not username or not senha:
            return jsonify({'erro': 'Username e senha são obrigatórios'}), 400
        
        if len(username) < 3:
            return jsonify({'erro': 'Username deve ter pelo menos 3 caracteres'}), 400
        
        if len(senha) < 4:
            return jsonify({'erro': 'Senha deve ter pelo menos 4 caracteres'}), 400
        
        if Usuario.query.filter_by(username=username).first():
            return jsonify({'erro': 'Username já existe'}), 400
        
        usuario = Usuario(
            username=username,
            senha=generate_password_hash(senha)
        )
        
        try:
            db.session.add(usuario)
            db.session.commit()
            return jsonify({'sucesso': True}), 201
        except Exception as e:
            db.session.rollback()
            return jsonify({'erro': 'Erro ao registrar'}), 500
    
    return render_template('login.html')

@app.route('/login', methods=['POST'])
def login():
    """Faz login do usuário"""
    data = request.get_json()
    username = data.get('username', '').strip()
    senha = data.get('senha', '').strip()
    
    if not username or not senha:
        return jsonify({'erro': 'Username e senha são obrigatórios'}), 400
    
    usuario = Usuario.query.filter_by(username=username).first()
    
    if usuario and check_password_hash(usuario.senha, senha):
        session.permanent = True
        session['usuario_id'] = usuario.id
        session['username'] = usuario.username
        return jsonify({'sucesso': True}), 200
    
    return jsonify({'erro': 'Username ou senha inválidos'}), 401

@app.route('/logout')
def logout():
    """Faz logout do usuário"""
    session.clear()
    return redirect(url_for('index'))

# ==================== ROTAS DE PÁGINA ====================

@app.route('/')
def index():
    """Página inicial"""
    if 'usuario_id' in session:
        return redirect(url_for('dashboard'))
    return render_template('login.html')

@app.route('/dashboard')
def dashboard():
    """Dashboard do bolão"""
    if 'usuario_id' not in session:
        return redirect(url_for('index'))
    
    return render_template('dashboard.html')

# ==================== API DE JOGOS ====================

@app.route('/api/jogos')
def api_get_jogos():
    """Retorna todos os jogos com palpites do usuário"""
    if 'usuario_id' not in session:
        return jsonify({'erro': 'Não autenticado'}), 401
    
    usuario_id = session['usuario_id']
    jogos = Jogo.query.order_by(Jogo.numero).all()
    
    resultado = []
    for jogo in jogos:
        palpite = Palpite.query.filter_by(
            usuario_id=usuario_id,
            jogo_id=jogo.id
        ).first()
        
        resultado.append({
            'id': jogo.id,
            'numero': jogo.numero,
            'time1': jogo.time1,
            'time2': jogo.time2,
            'resultado': jogo.resultado,
            'placar': jogo.placar,
            'data_jogo': jogo.data_jogo.isoformat(),
            'meu_palpite': palpite.resultado if palpite else None,
            'meu_placar': palpite.placar_chute if palpite else None,
            'meus_pontos': palpite.pontos if palpite else 0,
            'acertei': palpite.acertou if palpite else False
        })
    
    return jsonify(resultado), 200

# ==================== API DE PALPITES ====================

@app.route('/api/palpites', methods=['POST'])
def api_criar_palpite():
    """Cria ou atualiza um palpite"""
    if 'usuario_id' not in session:
        return jsonify({'erro': 'Não autenticado'}), 401
    
    data = request.get_json()
    jogo_id = data.get('jogo_id')
    resultado = data.get('resultado', '').strip().upper()
    placar = data.get('placar', '').strip()  # Opcional: '2-1'
    
    if not jogo_id or resultado not in ['1', '2', 'X']:
        return jsonify({'erro': 'Dados inválidos'}), 400
    
    # Valida placar se foi fornecido
    if placar and not _validar_placar(placar):
        return jsonify({'erro': 'Placar inválido. Use formato: 2-1'}), 400
    
    jogo = Jogo.query.get(jogo_id)
    if not jogo:
        return jsonify({'erro': 'Jogo não encontrado'}), 404
    
    usuario_id = session['usuario_id']
    palpite = Palpite.query.filter_by(
        usuario_id=usuario_id,
        jogo_id=jogo_id
    ).first()
    
    if palpite:
        palpite.resultado = resultado
        palpite.placar_chute = placar if placar else None
        palpite.atualizado_em = datetime.utcnow()
    else:
        palpite = Palpite(
            usuario_id=usuario_id,
            jogo_id=jogo_id,
            resultado=resultado,
            placar_chute=placar if placar else None
        )
        db.session.add(palpite)
    
    # Se o jogo já tem resultado, calcula pontos imediatamente
    if jogo.resultado:
        palpite.calcular_pontos(jogo.resultado, jogo.placar)
    
    try:
        db.session.commit()
        return jsonify({'sucesso': True}), 201
    except Exception as e:
        db.session.rollback()
        return jsonify({'erro': 'Erro ao salvar palpite'}), 500

def _validar_placar(placar):
    """Valida formato do placar (ex: 2-1)"""
    try:
        parts = placar.split('-')
        if len(parts) != 2:
            return False
        int(parts[0])
        int(parts[1])
        return True
    except:
        return False

# ==================== API DE PLACAR ====================

@app.route('/api/placar')
def api_placar():
    """Retorna placar de todos os jogadores com sistema de pontuação"""
    if 'usuario_id' not in session:
        return jsonify({'erro': 'Não autenticado'}), 401
    
    usuarios = Usuario.query.all()
    placar = []
    
    for usuario in usuarios:
        total_pontos = 0
        total_acertos = 0
        total_palpites = 0
        
        palpites = Palpite.query.filter_by(usuario_id=usuario.id).all()
        for palpite in palpites:
            total_palpites += 1
            total_pontos += palpite.pontos
            if palpite.acertou:
                total_acertos += 1
        
        placar.append({
            'username': usuario.username,
            'pontos': total_pontos,
            'acertos': total_acertos,
            'total_palpites': total_palpites
        })
    
    # Ordena por pontos
    placar.sort(key=lambda x: x['pontos'], reverse=True)
    
    return jsonify(placar), 200

# ==================== API DE ADMIN (Atualizar Resultados) ====================

@app.route('/api/admin/resultado/<int:jogo_id>', methods=['PUT'])
def api_atualizar_resultado(jogo_id):
    """Atualiza resultado de um jogo e recalcula pontos"""
    # Aqui você pode adicionar autenticação de admin
    
    data = request.get_json()
    resultado = data.get('resultado', '').strip().upper()  # '1', '2', 'X'
    placar = data.get('placar', '').strip()  # '2-1'
    
    if resultado not in ['1', '2', 'X']:
        return jsonify({'erro': 'Resultado inválido. Use 1, 2 ou X'}), 400
    
    jogo = Jogo.query.get(jogo_id)
    if not jogo:
        return jsonify({'erro': 'Jogo não encontrado'}), 404
    
    try:
        # Atualiza jogo
        jogo.resultado = resultado
        if placar:
            jogo.placar = placar
            parts = placar.split('-')
            if len(parts) == 2:
                jogo.gols_time1 = int(parts[0])
                jogo.gols_time2 = int(parts[1])
        
        # Recalcula pontos de todos os palpites desse jogo
        palpites = Palpite.query.filter_by(jogo_id=jogo_id).all()
        for palpite in palpites:
            palpite.calcular_pontos(resultado, placar)
        
        db.session.commit()
        
        return jsonify({
            'sucesso': True,
            'mensagem': f'Resultado atualizado. {len(palpites)} palpites recalculados.'
        }), 200
        
    except Exception as e:
        db.session.rollback()
        return jsonify({'erro': f'Erro ao atualizar: {str(e)}'}), 500

def _validar_placar(placar):
    """Valida formato do placar (ex: 2-1)"""
    try:
        parts = placar.split('-')
        if len(parts) != 2:
            return False
        int(parts[0])
        int(parts[1])
        return True
    except:
        return False

# ==================== API DE SINCRONIZAÇÃO ====================

@app.route('/api/sync')
def api_sync():
    """Sincroniza jogos e resultados com a API da Copa 2026"""
    api_key = os.getenv('FOOTBALL_DATA_KEY', '')
    
    if not api_key:
        return jsonify({
            'erro': 'FOOTBALL_DATA_KEY não configurada',
            'info': 'Defina em .env: FOOTBALL_DATA_KEY=sua-chave-aqui'
        }), 400
    
    try:
        from sync_api import SyncAPI
        sync = SyncAPI(api_key)
        
        # Testa conexão
        if not sync.testar_conexao():
            return jsonify({'erro': 'Falha ao conectar com a API'}), 500
        
        # Sincroniza
        sincronizados = sync.sincronizar_jogos()
        
        return jsonify({
            'sucesso': True,
            'mensagem': f'{sincronizados} jogos sincronizados',
            'timestamp': datetime.utcnow().isoformat()
        }), 200
    
    except Exception as e:
        return jsonify({'erro': f'Erro na sincronização: {str(e)}'}), 500

# ==================== INICIALIZAÇÃO ====================

def criar_banco_dados():
    """Cria tabelas e dados iniciais"""
    with app.app_context():
        db.create_all()
        
        # Verifica se já tem dados
        if Jogo.query.count() == 0:
            print('📝 Banco vazio. Use "python sync_api.py" para popular com dados da Copa 2026')

if __name__ == '__main__':
    criar_banco_dados()
    
    # Inicia scheduler de auto-update (opcional)
    try:
        from scheduler import iniciar_scheduler
        iniciar_scheduler()
    except Exception as e:
        print(f'⚠️  Scheduler desativado: {e}')
    
    app.run(debug=True, host='0.0.0.0', port=5000)
