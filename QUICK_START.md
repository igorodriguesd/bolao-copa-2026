# ⚡ Quick Start - Começa em 5 minutos

## 🎯 Objetivo
Bolão com sincronização automática de TODOS os 64 jogos da Copa 2026.

## ⏱️ Tempo total: ~5 minutos

---

## 1️⃣ Setup da API (2 min)

### A. Registre (GRÁTIS)

Abra: https://www.football-data.org/

1. Clique "Register"
2. Preencha email + senha
3. Confirme email
4. Faça login
5. Vá em: https://www.football-data.org/client/register
6. Copie seu token (um texto bem longo)

### B. Configure .env

Crie arquivo `.env` na raiz do projeto:

```env
FOOTBALL_DATA_KEY=seu-token-copiado-aqui
```

**Pronto!** Salve o arquivo.

---

## 2️⃣ Instala e Roda (3 min)

```bash
# Instala dependências
pip install -r requirements.txt

# Sincroniza todos os 64 jogos da Copa
python sync_api.py

# Inicia o app
python app.py
```

### Saída esperada:

```
✅ Conexão com API estabelecida!

🔄 Sincronizando jogos...
  ✅ Jogo #1: ...
  ✅ Jogo #2: ...
  [... mais 62 jogos ...]

✅ Sincronização concluída!
  📝 Novos jogos: 64
  🔄 Atualizados: 0

✅ Scheduler iniciado - Atualiza a cada 30 minutos

 * Running on http://localhost:5000
```

---

## 3️⃣ Uso (1 min)

### Abra no navegador:

```
http://localhost:5000
```

### Registre:
- Username: `seu_username`
- Senha: `sua_senha`

### Faça login

### Pronto! 🎉

Você vê:
- ✅ Todos os 64 jogos da Copa
- ✅ Seus palpites
- ✅ Ranking em tempo real
- ✅ Pontos sendo atualizados

---

## 🔄 Como funciona

```
Seu PC
  ↓
App Flask (localhost:5000)
  ↓
Scheduler (a cada 30 min)
  ↓
API football-data.org (jogos + resultados)
  ↓
Banco SQLite
  ↓
Dashboard atualizado
```

---

## ⚙️ Customizações (opcional)

### Mudar intervalo de atualização

Edite `scheduler.py`:

```python
trigger=IntervalTrigger(minutes=15)  # De 30 pra 15 minutos
```

### Desativar auto-update

Comente em `app.py`:

```python
# from scheduler import iniciar_scheduler
# iniciar_scheduler()
```

### Rodar manualmente

```bash
python sync_api.py
```

---

## 🐛 Problemas?

### "FOOTBALL_DATA_KEY não encontrada"

→ Crie arquivo `.env` com sua chave

### "Nenhum jogo encontrado"

→ Copa 2026 ainda não começou (jogos aparecem ~30 dias antes)

### Porta 5000 já em uso

→ Mude em `app.py`: `port=5001`

---

## 📊 Sistema de Pontuação

| Acerto | Pontos |
|--------|--------|
| Placar exato (2-1) | 3 pontos |
| Só resultado | 1 ponto |
| Erro | 0 pontos |

---

## 📁 Arquivos importantes

- `app.py` - Backend principal
- `sync_api.py` - Sincronização com API
- `scheduler.py` - Atualização automática
- `.env` - Sua API KEY
- `templates/` - Páginas HTML
- `static/` - CSS e JavaScript

---

## 🚀 Deploy (24h grátis)

Quer rodar no servidor 24h?

1. Cria conta em https://railway.app
2. Conecta seu GitHub
3. Deploy automático!

Custo: ~$5/mês (ou free tier com limites)

---

## 📚 Próximos passos

- Leia `SYNC_API.md` para detalhes sobre API
- Leia `RANKING.md` para sistema de pontuação
- Leia `README.md` para tudo em detalhes

---

**Status:** Tá pronto! Entra e joga! ⚽🎯
