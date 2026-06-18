# 🔄 Sincronização Automática com API da Copa 2026

Este guia mostra como configurar a sincronização automática de jogos e resultados da Copa do Mundo 2026.

## 🎯 O que faz

- ✅ Busca **TODOS os jogos da Copa 2026** automaticamente
- ✅ Popula o banco de dados
- ✅ Atualiza resultados **a cada 30 minutos**
- ✅ Recalcula pontos automaticamente
- ✅ Sem necessidade de inserir jogos manualmente

## 📋 Pré-requisitos

```bash
pip install -r requirements.txt
```

Nova dependências:
- `requests` - Chamadas HTTP
- `APScheduler` - Scheduler automático
- `python-dotenv` - Variáveis de ambiente

## 🚀 Setup (3 passos)

### Passo 1: Registre na API (Grátis)

1. Acesse: https://www.football-data.org/
2. Clique em "Register" (canto superior direito)
3. Preencha o formulário
4. Confirme email
5. Faça login
6. Acesse: https://www.football-data.org/client/register
7. **Copie sua API KEY** (um token bem longo)

### Passo 2: Configure .env

Crie arquivo `.env` na raiz do projeto:

```env
FOOTBALL_DATA_KEY=seu-token-muito-longo-aqui
```

**Exemplo:**
```env
FOOTBALL_DATA_KEY=abc123def456ghi789jkl012mno345pqr678stu901vwx234
```

### Passo 3: Sincronize

#### Opção A: Sincronizar uma vez (manual)

```bash
python sync_api.py
```

Exemplo de saída:
```
✅ Conexão com API estabelecida!

🔄 Sincronizando jogos...
  ✅ Jogo #1: 2-1
  ✅ Jogo #2: 0-0
  ✅ Jogo #3: 1-2
  ...

✅ Sincronização concluída!
  📝 Novos jogos: 64
  🔄 Atualizados: 0
```

#### Opção B: Auto-update contínuo

```bash
python app.py
```

Quando você roda o app normalmente:
- ✅ Scheduler inicia automaticamente
- ✅ Atualiza a cada 30 minutos
- ✅ Roda em background
- ✅ Sem travamentos

Saída:
```
✅ Scheduler iniciado - Atualiza a cada 30 minutos

⏰ Verificando novos resultados...
🔄 Sincronizando jogos...
  ✅ Jogo #1: 2-1
✅ Sincronização concluída!
```

## 🔌 Sincronização via HTTP

Você também pode sincronizar via API:

```bash
curl http://localhost:5000/api/sync
```

Resposta:
```json
{
  "sucesso": true,
  "mensagem": "64 jogos sincronizados",
  "timestamp": "2026-06-20T14:30:45.123456"
}
```

## ⚙️ Customização

### Mudar intervalo de atualização

Edite `scheduler.py`:

```python
# De 30 minutos para 15 minutos
scheduler.add_job(
    atualizar_resultados,
    trigger=IntervalTrigger(minutes=15),  # ← Mude aqui
    ...
)
```

### Desativar auto-update

Se quiser rodar manualmente, comente em `app.py`:

```python
# try:
#     from scheduler import iniciar_scheduler
#     iniciar_scheduler()
# except Exception as e:
#     print(f'⚠️  Scheduler desativado: {e}')
```

### Rodar em horário específico

Use `CronTrigger` em vez de `IntervalTrigger`:

```python
from apscheduler.triggers.cron import CronTrigger

scheduler.add_job(
    atualizar_resultados,
    trigger=CronTrigger(hour='14,20', minute='0'),  # 14h e 20h
    ...
)
```

## 📊 Dados sincronizados

Para cada jogo, a API fornece:

```json
{
  "numero": 1,
  "time1": "Brasil",
  "time2": "Sérvia",
  "resultado": "1",
  "placar": "2-1",
  "gols_time1": 2,
  "gols_time2": 1,
  "data_jogo": "2026-06-20T14:00:00"
}
```

## 🔒 Segurança

⚠️ **IMPORTANTE**

- Nunca commit `.env` no Git
- Já tá em `.gitignore`, mas confira
- Se vazar sua API KEY, regenere em football-data.org

```bash
# Ver .gitignore
cat .gitignore
```

## 🐛 Troubleshooting

### "FOOTBALL_DATA_KEY não configurada"

**Solução:**
1. Crie arquivo `.env`
2. Adicione sua chave
3. Reinicie o app

### "Erro ao conectar com a API"

**Possíveis causas:**
- API KEY inválida
- Sem internet
- Limite de requests atingido (100/dia)

**Solução:**
```bash
# Teste sua chave
python -c "from sync_api import SyncAPI; SyncAPI('sua-chave').testar_conexao()"
```

### "Nenhum jogo encontrado"

**Possível causa:** Copa 2026 ainda não começou

**Solução:** Jogos aparecem quando faltam ~30 dias pra Copa

### Scheduler não inicia

**Causa:** `APScheduler` não instalado

**Solução:**
```bash
pip install APScheduler
```

## 📈 Monitoramento

### Ver quantos jogos no banco

```python
from app import app, Jogo

with app.app_context():
    total = Jogo.query.count()
    finalizados = Jogo.query.filter(Jogo.resultado != None).count()
    print(f'Total: {total}, Finalizados: {finalizados}')
```

### Ver última sincronização

O app printa timestamp de cada sincronização. Confira os logs.

### Verificar se resultado foi atualizado

```bash
# Visita o dashboard
# Jogos com resultados mostram placar destacado
# Pontos são calculados automaticamente
```

## 🎯 Fluxo completo

```
1. Setup (registra em football-data.org)
   ↓
2. Configure .env
   ↓
3. Roda python app.py
   ↓
4. Scheduler inicia
   ↓
5. A cada 30 min:
   - Busca jogos na API
   - Atualiza banco
   - Recalcula pontos
   - Atualiza ranking
   ↓
6. Dashboard mostra:
   - Todos os jogos da Copa
   - Resultados em tempo real
   - Ranking atualizado
```

## 📚 Próximos passos

- [ ] Painel de admin pra controlar atualizações
- [ ] Notificação quando jogo termina
- [ ] Histórico de atualizações
- [ ] Estatísticas detalhadas
- [ ] Exportar dados em CSV/PDF

---

**Versão:** 2.1  
**Data:** Junho 2026  
**Status:** Pronto pra Copa! ⚽
