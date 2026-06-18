# Sistema de Ranking e Pontuação

## 📊 Como funciona a pontuação

### Tabela de Pontos

| Resultado | Pontos | Exemplo |
|-----------|--------|---------|
| **Placar Exato** | 3 pontos | Chutou 2-1 e foi 2-1 ✅ |
| **Só Resultado** | 1 ponto | Chutou Brasil vencer (2-1) e foi Brasil vencer (3-0) ✅ |
| **Erro** | 0 pontos | Chutou Brasil e foi Sérvia ❌ |

### Exemplo Prático

**Jogo: Brasil vs Sérvia**

```
Resultado Real: 2-1 (Brasil vence com placar 2-1)

Palpite 1: Resultado "1" (Brasil vence)
  → Acertou resultado ✓
  → Não chutou placar exato
  → Ganhou: 1 ponto

Palpite 2: Resultado "1" (Brasil vence) + Placar "2-1"
  → Acertou resultado ✓
  → Acertou placar exato ✓
  → Ganhou: 3 pontos 🎯

Palpite 3: Resultado "2" (Sérvia vence)
  → Errou resultado ✗
  → Ganhou: 0 pontos
```

---

## 🔧 Como atualizar resultados

### Opção 1: Manual (Sem API)

#### Usando Python:

```python
from admin import atualizar_resultado_jogo

# Atualiza jogo #1
atualizar_resultado_jogo(jogo_id=1, resultado='1', placar='2-1')
```

#### Usando cURL:

```bash
curl -X PUT http://localhost:5000/api/admin/resultado/1 \
  -H "Content-Type: application/json" \
  -d '{"resultado": "1", "placar": "2-1"}'
```

#### Via interface web:
Você pode criar um admin panel (veja abaixo)

---

## 🌐 Integração com APIs

Existem 3 opções principais:

### ✅ Opção 1: football-data.org (RECOMENDADO)

**Melhor opção para Copa 2026**

#### Setup:

1. Registre em: https://www.football-data.org/
2. Gere sua API KEY (gratuito)
3. Código:

```python
from admin import FootballDataAPI

api = FootballDataAPI('sua-api-key-aqui')

# Listar todos os jogos
jogos = api.listar_jogos('WC')  # WC = World Cup

for jogo in jogos:
    print(f"{jogo['homeTeam']['name']} vs {jogo['awayTeam']['name']}")

# Atualizar resultado de um jogo
resultado = api.obter_resultado_jogo('WC', jogo_numero=1)

if resultado:
    print(f"Resultado: {resultado['placar']}")
```

**Vantagens:**
- Gratuito (100 requests/dia)
- Dados confiáveis (oficial)
- Suporta 100+ competições
- Fácil de usar

**Desvantagens:**
- 100 requests/dia limite
- Precisa registrar

**Competições suportadas:**
- `WC` = Copa do Mundo
- `CL` = Champions League
- `BL1` = Bundesliga
- `SA` = Serie A
- `BS` = Brasileirão

---

### ⚡ Opção 2: ESPN API

**Sem chave necessária, mas menos estruturado**

```python
from admin import EspnAPI

api = EspnAPI()
# Requer web scraping pra dados brasileiros
# Não recomendado pra produção
```

**Vantagens:**
- Sem chave
- Sem limite

**Desvantagens:**
- Sem API oficial
- Requer scraping
- Menos confiável

---

### 💰 Opção 3: API-Football (RapidAPI)

**Mais completa, mas paga**

#### Setup:

1. Registre em: https://rapidapi.com/api-sports/api/api-football
2. Gere sua chave RapidAPI
3. Código:

```python
from admin import ApiFootballRapid

api = ApiFootballRapid('sua-chave-rapidapi')

resultado = api.obter_resultado(fixture_id=123456)
print(resultado)
```

**Vantagens:**
- Super completa
- Dados em tempo real
- Estatísticas detalhadas

**Desvantagens:**
- Paga (~$50/mês pra uso sem limites)
- Pode ser complexa

---

## 📝 Script automático pra atualizar resultados

Crie um arquivo `update_scores.py`:

```python
#!/usr/bin/env python
"""
Script pra atualizar resultados automaticamente
Rode com: python update_scores.py
"""

from admin import FootballDataAPI, atualizar_resultado_jogo
from app import app, db, Jogo

API_KEY = 'sua-api-key-aqui'
COMPETICAO = 'WC'  # Copa do Mundo

def atualizar_todos_resultados():
    """Atualiza resultados de todos os jogos do banco"""
    api = FootballDataAPI(API_KEY)
    
    with app.app_context():
        jogos = Jogo.query.all()
        
        for jogo in jogos:
            resultado = api.obter_resultado_jogo(COMPETICAO, jogo.numero)
            
            if resultado and resultado['status'] in ['FINISHED', 'LIVE']:
                if jogo.resultado != resultado['resultado']:
                    atualizar_resultado_jogo(
                        jogo_id=jogo.id,
                        resultado=resultado['resultado'],
                        placar=resultado['placar']
                    )
                    print(f"✅ Jogo #{jogo.numero}: {resultado['placar']}")
                else:
                    print(f"⏭️  Jogo #{jogo.numero}: Sem alterações")
            else:
                print(f"⏰ Jogo #{jogo.numero}: Ainda não jogou")

if __name__ == '__main__':
    atualizar_todos_resultados()
```

Rode com:
```bash
python update_scores.py
```

---

## 🎯 Admin Panel (Opcional)

Adicione esta rota ao `app.py` pra criar interface de admin:

```python
@app.route('/admin')
def admin_panel():
    """Painel de admin"""
    return render_template('admin.html')

@app.route('/admin/jogos')
def admin_get_jogos():
    """Lista jogos pra editar"""
    jogos = Jogo.query.all()
    return jsonify([{
        'id': j.id,
        'numero': j.numero,
        'times': f"{j.time1} vs {j.time2}",
        'resultado': j.resultado,
        'placar': j.placar
    } for j in jogos])
```

---

## 📊 Acompanhando o placar

A API `/api/placar` retorna:

```json
[
  {
    "username": "Diego",
    "pontos": 12,
    "acertos": 5,
    "total_palpites": 8
  },
  {
    "username": "Igor",
    "pontos": 10,
    "acertos": 4,
    "total_palpites": 8
  }
]
```

Ordenado por pontos (maior primeiro).

---

## 🔐 Segurança

⚠️ **IMPORTANTE**: 

- Nunca exponha sua API KEY no código público
- Use variáveis de ambiente:

```python
import os

API_KEY = os.getenv('FOOTBALL_DATA_KEY', 'default-key')
```

Crie `.env`:

```
FOOTBALL_DATA_KEY=sua-chave-secreta-aqui
```

---

## 🐛 Troubleshooting

### "Erro ao atualizar: Invalid resultado"

Certifique-se que resultado é '1', '2' ou 'X'

### "Placar inválido"

Formato deve ser `2-1` (com hífen)

### "API retorna None"

- Checa sua API KEY
- Checa sua conexão internet
- Verifica se o jogo existe na competição

---

## 📚 Próximas melhorias

- [ ] Admin panel web
- [ ] Auto-update a cada 30 minutos
- [ ] Notificações quando resultado sai
- [ ] Historico de changes
- [ ] Ranking semanal/mensal

