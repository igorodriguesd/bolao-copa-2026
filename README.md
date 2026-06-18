# Bolão - Sistema de Palpites

Um app minimalista para criar bolões com seus amigos, registrar palpites e acompanhar o placar em tempo real.

## 🎯 Funcionalidades

- ✅ Login e registro de usuários
- ✅ Registro de palpites por jogo (resultado + placar exato)
- ✅ **Sistema de pontuação inteligente:**
  - 3 pontos: Placar exato
  - 1 ponto: Só resultado (vencedor)
  - 0 pontos: Erro
- ✅ Placar em tempo real com ranking
- ✅ Cálculo automático de acertos
- ✅ Integração com APIs de futebol (football-data.org, ESPN, API-Football)
- ✅ Interface minimalista e responsiva
- ✅ Segurança básica (hash de senhas, validação de entrada)

## 🛠 Requisitos

- Python 3.8+
- pip (gerenciador de pacotes Python)

## 📦 Instalação

### 1. Clone ou baixe o projeto

```bash
cd bolao-project
```

### 2. Crie um ambiente virtual (recomendado)

```bash
python -m venv venv
```

#### Windows:
```bash
venv\Scripts\activate
```

#### Mac/Linux:
```bash
source venv/bin/activate
```

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```

## 🚀 Executando o projeto

### Desenvolvimento local

```bash
python app.py
```

A aplicação estará rodando em: **http://localhost:5000**

### Primeiro acesso

1. Clica em "Registrar"
2. Cria um username e senha
3. Faça login
4. Está pronto! Adicione os jogos no banco de dados (veja seção abaixo)

## 📊 Sistema de Pontuação

| Resultado | Pontos | Exemplo |
|-----------|--------|---------|
| Placar Exato | 3 pontos | Chutou 2-1 e foi 2-1 ✅ |
| Só Resultado | 1 ponto | Chutou Brasil vencer e foi Brasil vencer ✅ |
| Erro | 0 pontos | Chutou Brasil e foi Sérvia ❌ |

Veja `RANKING.md` para mais detalhes sobre o sistema de pontuação e como integrar com APIs.

## ⚽ Adicionando Jogos

### ✨ Opção 1: Automático com API (RECOMENDADO)

Sincroniza **TODOS os 64 jogos da Copa 2026** automaticamente:

```bash
# 1. Configure .env com sua API KEY (veja abaixo)
# 2. Rode:
python sync_api.py

# Pronto! 64 jogos adicionados
```

**Depois, o app atualiza resultados automaticamente a cada 30 minutos!**

Veja `SYNC_API.md` para setup completo.

### Opção 2: Manual (seed_jogos.py)

```bash
python seed_jogos.py
```

## 🔄 Sincronização Automática

Quando você roda:

```bash
python app.py
```

O sistema:
1. ✅ Busca todos os jogos da Copa via API
2. ✅ Atualiza resultados a cada 30 minutos
3. ✅ Recalcula pontos automaticamente
4. ✅ Roda em background (sem travamentos)

## 🌐 Atualizando Resultados

### ✨ Opção 1: Automático (PADRÃO)

O app atualiza **automaticamente** a cada 30 minutos:

```bash
python app.py  # Inicia com scheduler ativo
```

Sem fazer nada, o sistema:
- Conecta na API da Copa
- Busca novos resultados
- Atualiza placar
- Recalcula pontos
- Tudo automático!

### Opção 2: Manual via Terminal

```bash
python sync_api.py
```

### Opção 3: Manual via HTTP

```bash
curl http://localhost:5000/api/sync
```

Veja `SYNC_API.md` para mais detalhes sobre setup da API.

## 🔐 Segurança

### O que está implementado:

- **Hash de senhas**: Senhas são criptografadas com werkzeug.security
- **Sessões**: Usuário precisa estar autenticado para acessar palpites
- **Validação de entrada**: Username, palpites e placares são validados
- **SQL Injection prevention**: Usando SQLAlchemy ORM
- **CSRF protection**: Flask gerencia automaticamente

### O que você deve fazer em produção:

1. Mude `SECRET_KEY` em `app.py`:
```python
app.config['SECRET_KEY'] = 'sua-chave-secreta-muito-longa-aqui'
```

2. Desative debug mode:
```python
app.run(debug=False)  # Em produção
```

3. Use HTTPS sempre que possível

## 📁 Estrutura do Projeto

```
bolao-project/
├── app.py                 # Backend Flask (MAIN)
├── admin.py              # Admin tools e integração com APIs
├── seed_jogos.py         # Script pra adicionar jogos
├── requirements.txt      # Dependências Python
├── README.md             # Este arquivo
├── RANKING.md            # Documentação do sistema de pontuação
├── .env.example
├── .gitignore
│
├── templates/
│   ├── login.html        # Página de login/registro
│   └── dashboard.html    # Dashboard principal
│
└── static/
    ├── style.css         # Estilos (minimalista, sem inline)
    ├── auth.js          # Lógica de autenticação
    └── dashboard.js     # Lógica do dashboard
```

## 🌐 Deploy (Gratuito 24h)

### Railway (recomendado)

1. Cria conta em [railway.app](https://railway.app)
2. Conecta seu repositório GitHub
3. Cria variável `SECRET_KEY` em "Variables"
4. Deploy automático!

Custo: ~$5/mês (ou free tier limitado)

### Render

1. Cria conta em [render.com](https://render.com)
2. Novo Web Service
3. Conecta seu repo
4. Deploy

## 📝 API Endpoints

### Autenticação
- `POST /registrar` - Registra novo usuário
- `POST /login` - Faz login
- `GET /logout` - Faz logout

### Dados
- `GET /api/jogos` - Lista jogos com palpites do usuário
- `POST /api/palpites` - Cria/atualiza palpite
- `GET /api/placar` - Placar de todos os jogadores

### Admin
- `PUT /api/admin/resultado/<id>` - Atualiza resultado do jogo

## 🐛 Troubleshooting

### "ImportError: No module named 'flask'"

```bash
pip install -r requirements.txt
```

### "Erro ao conectar ao banco"

Delete o arquivo `bolao.db` e inicie novamente. Ele será recriado.

### Porta 5000 já está em uso

```bash
python app.py --port 5001
```

## 📚 Próximas Melhorias

- [ ] Admin panel web
- [ ] Email verification para registro
- [ ] Sistema de convites para bolões privados
- [ ] Ranking com histórico
- [ ] Notificações quando resultado é liberado
- [ ] Auto-atualização de resultados via API
- [ ] Exportar ranking em PDF

## 💡 Notas de Desenvolvimento

- **Frontend**: Vanilla HTML/CSS/JS - sem frameworks
- **Backend**: Flask simples e direto
- **Banco**: SQLite - fácil de expandir pra PostgreSQL
- **Código**: Comentado e bem estruturado
- **CSS**: Variáveis CSS, sem inline styles, design minimalista
- **APIs**: Suporte pra multiple fontes de dados

## 📞 Suporte

Se encontrar problemas:

1. Confira se tem Python 3.8+
2. Ativa o venv
3. Verifica o console do navegador (browser dev tools)
4. Confere os logs do Flask no terminal

---

**Criado por**: Bolão Project  
**Última atualização**: Junho 2026
**Versão**: 2.0 (com ranking inteligente)

## 🛠 Requisitos

- Python 3.8+
- pip (gerenciador de pacotes Python)

## 📦 Instalação

### 1. Clone ou baixe o projeto

```bash
cd bolao-project
```

### 2. Crie um ambiente virtual (recomendado)

```bash
python -m venv venv
```

#### Windows:
```bash
venv\Scripts\activate
```

#### Mac/Linux:
```bash
source venv/bin/activate
```

### 3. Instale as dependências

```bash
pip install -r requirements.txt
```

## 🚀 Executando o projeto

### Desenvolvimento local

```bash
python app.py
```

A aplicação estará rodando em: **http://localhost:5000**

### Primeiro acesso

1. Clica em "Registrar"
2. Cria um username e senha
3. Faça login
4. Está pronto! Adicione os jogos no banco de dados (veja seção abaixo)

## 📊 Adicionando Jogos

Os jogos podem ser adicionados de 3 formas:

### Opção 1: Através do Python (recomendado)

```python
from app import app, db, Jogo
from datetime import datetime

with app.app_context():
    novo_jogo = Jogo(
        numero=1,
        time1='Brasil',
        time2='Sérvia',
        data_jogo=datetime(2026, 6, 20, 14, 0)
    )
    db.session.add(novo_jogo)
    db.session.commit()
```

### Opção 2: Editar diretamente o banco SQLite

Use uma ferramenta como SQLiteStudio ou DB Browser for SQLite.

## 🔐 Segurança

### O que está implementado:

- **Hash de senhas**: Senhas são criptografadas com werkzeug.security
- **Sessões**: Usuário precisa estar autenticado para acessar palpites
- **Validação de entrada**: Username e palpites são validados tanto no frontend quanto no backend
- **SQL Injection prevention**: Usando SQLAlchemy ORM
- **CSRF protection**: Flask gerencia automaticamente

### O que você deve fazer em produção:

1. Mude `SECRET_KEY` em `app.py`:
```python
app.config['SECRET_KEY'] = 'sua-chave-secreta-muito-longa-aqui'
```

2. Desative debug mode:
```python
app.run(debug=False)  # Em produção
```

3. Use HTTPS sempre que possível

## 📁 Estrutura do Projeto

```
bolao-project/
├── app.py                 # App principal Flask
├── requirements.txt       # Dependências Python
├── bolao.db              # Banco de dados SQLite (criado automaticamente)
│
├── templates/
│   ├── login.html        # Página de login/registro
│   └── dashboard.html    # Dashboard principal
│
└── static/
    ├── style.css         # Estilos (minimalista, sem inline)
    ├── auth.js          # Lógica de autenticação
    └── dashboard.js     # Lógica do dashboard
```

## 🌐 Deploy (Gratuito 24h)

### Railway (recomendado)

1. Cria conta em [railway.app](https://railway.app)
2. Conecta seu repositório GitHub
3. Cria variável `SECRET_KEY` em "Variables"
4. Deploy automático!

Custo: ~$5/mês (ou free tier limitado)

### Render

1. Cria conta em [render.com](https://render.com)
2. Novo Web Service
3. Conecta seu repo
4. Deploy

## 📝 API Endpoints

### Autenticação
- `POST /registrar` - Registra novo usuário
- `POST /login` - Faz login
- `GET /logout` - Faz logout

### Dados
- `GET /api/jogos` - Lista jogos com palpites do usuário
- `POST /api/palpites` - Cria/atualiza palpite
- `GET /api/placar` - Placar de todos os jogadores

## 🐛 Troubleshooting

### "ImportError: No module named 'flask'"

```bash
pip install -r requirements.txt
```

### "Erro ao conectar ao banco"

Delete o arquivo `bolao.db` e inicie novamente. Ele será recriado.

### Porta 5000 já está em uso

```bash
python app.py --port 5001
```

## 📚 Próximas Melhorias

- [ ] Adicionar admin panel pra gerenciar jogos
- [ ] Email verification para registro
- [ ] Sistema de convites para bolões privados
- [ ] Ranking com histórico
- [ ] Notificações quando resultado é liberado
- [ ] Integração com API de futebol (scores ao vivo)

## 💡 Notas de Desenvolvimento

- **Frontend**: Vanilla HTML/CSS/JS - sem frameworks
- **Backend**: Flask simples e direto
- **Banco**: SQLite - fácil de expandir pra PostgreSQL
- **Código**: Comentado e bem estruturado
- **CSS**: Variáveis CSS, sem inline styles, design minimalista

## 📞 Suporte

Se encontrar problemas:

1. Confira se tem Python 3.8+
2. Ativa o venv
3. Verifica o console do navegador (browser dev tools)
4. Confere os logs do Flask no terminal

---

**Criado por**: Bolão Project  
**Última atualização**: Junho 2026
