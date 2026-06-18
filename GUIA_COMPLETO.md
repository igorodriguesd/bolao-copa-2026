# 🎯 GUIA COMPLETO - Bolão Online da Copa 2026
## Do zero ao deploy 24h grátis

**Tempo total:** ~1 hora  
**Dificuldade:** ⭐⭐ (bem tranquilo)  
**Resultado:** Bolão 24h online que você compartilha com amigos

---

# 📋 ÍNDICE

1. [Preparação](#preparação)
2. [Setup Local](#setup-local)
3. [Configurar API](#configurar-api)
4. [Popular Jogos](#popular-jogos)
5. [Testar Localmente](#testar-localmente)
6. [Deploy Oracle Cloud](#deploy-oracle-cloud)
7. [Compartilhar com Amigos](#compartilhar-com-amigos)

---

# 🔧 PREPARAÇÃO

## O que você precisa

- [ ] Python 3.8+ instalado
- [ ] Um navegador (Chrome, Firefox, etc)
- [ ] Um editor de texto (VS Code recomendado)
- [ ] Git (opcional mas recomendado)
- [ ] Uma conta free no football-data.org
- [ ] Uma conta free no Oracle Cloud

---

# ⚙️ SETUP LOCAL

## Passo 1: Baixa a pasta do projeto

Copia a pasta `bolao-project` para seu PC.

Melhor lugar: `C:\Users\seu-usuario\Documents\bolao-project` (Windows)

## Passo 2: Abre terminal na pasta

**Windows (CMD):**
```bash
# Digita na barra de pesquisa
cmd

# Navega pra pasta
cd C:\Users\seu-usuario\Documents\bolao-project
```

**Mac/Linux:**
```bash
# Abre Terminal
# Navega pra pasta
cd ~/Documents/bolao-project
```

Deve ver:
```
C:\Users\seu-usuario\Documents\bolao-project>
```

## Passo 3: Cria ambiente virtual

```bash
python -m venv venv
```

Espera terminar (leva uns 30 segundos).

## Passo 4: Ativa ambiente virtual

**Windows:**
```bash
venv\Scripts\activate
```

**Mac/Linux:**
```bash
source venv/bin/activate
```

Deve aparecer `(venv)` no começo da linha:
```bash
(venv) C:\Users\seu-usuario\Documents\bolao-project>
```

## Passo 5: Instala dependências

```bash
pip install -r requirements.txt
```

Espera terminar (leva uns 2-3 minutos).

Deve ver no final:
```
Successfully installed Flask-3.2.3 requests-2.31.0 APScheduler-3.10.4 ...
```

---

# 🔑 CONFIGURAR API

## Passo 6: Registra em football-data.org

1. Abre navegador
2. Vai em: https://www.football-data.org/
3. Clica **"Register"** (canto superior direito)
4. Preenche:
   - Email: seu-email@gmail.com
   - Senha: algo forte
5. Confirma email (vai receber um link)
6. Faz login
7. Vai em: https://www.football-data.org/client/register
8. **Copia o TOKEN** (um texto bem longo tipo `abc123def456...`)

## Passo 7: Cria arquivo .env

Na pasta `bolao-project`, cria um arquivo chamado `.env`:

**Windows:** Clica direito → Novo → Arquivo de texto → Renomeia pra `.env`  
**Mac/Linux:** Terminal → `touch .env`

Abre o arquivo e escreve:

```
FOOTBALL_DATA_KEY=seu-token-copiado-aqui
SECRET_KEY=sua-chave-secreta-muito-longa
```

**Exemplo:**
```
FOOTBALL_DATA_KEY=abc123def456ghi789jkl012mno345pqrst678uvwxyz901
SECRET_KEY=minha-chave-super-secreta-bem-longa-12345
```

**Salva o arquivo.**

---

# ⚽ POPULAR JOGOS

## Passo 8: Sincroniza todos os 64 jogos da Copa

Terminal (com venv ativado):

```bash
python sync_api.py
```

Deve ver:

```
✅ Conexão com API estabelecida!

🔄 Sincronizando jogos...
  ✅ Jogo #1: 2-1
  ✅ Jogo #2: 0-0
  ... (mais 62 jogos) ...

✅ Sincronização concluída!
  📝 Novos jogos: 64
  🔄 Atualizados: 0
```

Se viu isso = **Sucesso!** ✅

---

# 🧪 TESTAR LOCALMENTE

## Passo 9: Roda o app localmente

Terminal (mesmo terminal, venv ainda ativado):

```bash
python app.py
```

Deve ver:

```
✅ Scheduler iniciado - Atualiza a cada 30 minutos
 * Running on http://localhost:5000
 * Press CTRL+C to quit
```

## Passo 10: Abre no navegador

1. Abre navegador
2. Digita na barra de endereço: `http://localhost:5000`
3. Entra no site

Você vê:
- Login/Registrar
- 64 jogos listados
- Campo pra fazer palpites

## Passo 11: Testa criando uma conta

1. Clica em "Registrar"
2. Cria um username (ex: `seu-nome`)
3. Cria uma senha (ex: `123456`)
4. Clica "Registrar"
5. Depois clica "Login"
6. Faz login com username + senha

Você vê:
- Todos os 64 jogos
- Seu placar vazio
- Botões pra fazer palpites

## Passo 12: Testa fazer um palpite

1. Clica num jogo (ex: Brasil vs Sérvia)
2. Clica num botão (Brasil, Empate ou Sérvia)
3. Vê a pontuação aparecer
4. Tenta com outro jogo

**Sucesso!** O app funciona localmente! ✅

## Passo 13: Para o app

No terminal, aperta: `Ctrl+C`

Deve voltar ao prompt normal:
```bash
(venv) C:\Users\seu-usuario\Documents\bolao-project>
```

---

# 🚀 DEPLOY ORACLE CLOUD

## Passo 14: Cria conta Oracle Cloud (GRÁTIS PARA SEMPRE)

1. Abre: https://www.oracle.com/cloud/free/
2. Clica "Start for free"
3. Preenche:
   - Email
   - Senha forte
   - País: Brasil
4. Vai receber email de confirmação
5. **Ativa a conta**
6. Faz login no painel Oracle

## Passo 15: Cria máquina virtual (VM)

No painel Oracle:

1. Procura por "Instances" (ou clica "Compute" → "Instances")
2. Clica **"Create Instance"**
3. Configura:

   **Name:** bolao-copa (ou qualquer nome)
   
   **Image:** Ubuntu 22.04 (free, já selecionado)
   
   **Shape:** Seleciona "Ampere" (free, 4 vCPU, 24GB RAM)
   
   **SSH Key:** Clica "Generate SSH key pair"
   - Salva o arquivo `.key` no seu PC
   - Nunca compartilha esse arquivo!
   
   **Virtual Cloud Network:** Deixa padrão
   
   **Subnet:** Deixa padrão

4. Clica **"Create"**

Espera ~2 minutos pra VM ligar.

## Passo 16: Pega o IP do servidor

Quando a VM ligar, você vê um **IP público** tipo:

```
140.238.123.456
```

**Salva esse IP em um bloco de notas!**

## Passo 17: Abre acesso à porta 5000

1. No painel Oracle, clica no nome da VM
2. Vai em "Primary VNIC" → "Subnet"
3. Clica em "Security Lists"
4. Clica na security list padrão
5. Clica "Add Ingress Rules"
6. Preenche:
   - **Source CIDR:** 0.0.0.0/0
   - **IP Protocol:** TCP
   - **Destination Port Range:** 5000
7. Clica "Add Ingress Rule"

**Pronto!** Porta aberta.

## Passo 18: Conecta no servidor via SSH

Terminal (novo terminal, pode desativar venv):

```bash
# Muda permissão da chave
chmod 400 /caminho/para/sua-chave.key

# Se a chave está em Downloads:
chmod 400 ~/Downloads/sua-chave.key

# Conecta no servidor
ssh -i ~/Downloads/sua-chave.key ubuntu@140.238.123.456
```

Pode pedir pra confirmar fingerprint, digita `yes`.

Você vai estar **dentro do servidor** quando ver:
```bash
ubuntu@instance-20260618-001:~$
```

## Passo 19: Instala Python e Git no servidor

Dentro do servidor, digita:

```bash
sudo apt update
sudo apt upgrade -y
sudo apt install python3-pip git screen -y
```

Aperta `y` se pedir confirmação.

Espera terminar (~2 minutos).

## Passo 20: Baixa seu projeto no servidor

```bash
git clone https://github.com/seu-usuario/bolao-project.git
cd bolao-project
```

Se não tiver GitHub, faz assim:

```bash
# Navega pra home
cd ~

# Cria pasta
mkdir bolao-project
cd bolao-project

# Abre VS Code ou editor
# Copia TODO o conteúdo do projeto pra cá (é chato mas funciona)
```

## Passo 21: Instala dependências no servidor

```bash
pip3 install -r requirements.txt
```

Espera terminar (~3 minutos).

## Passo 22: Cria arquivo .env no servidor

```bash
nano .env
```

Abre um editor no terminal. Escreve:

```
FOOTBALL_DATA_KEY=seu-token-aqui
SECRET_KEY=sua-chave-secreta-longa
```

Salva: aperta `Ctrl+O` → `Enter` → `Ctrl+X`

## Passo 23: Roda o app em background

```bash
screen -S bolao
```

Você entra numa nova "sessão" do terminal (vê que mudou a cor).

```bash
python3 app.py
```

Vê a saída:
```
✅ Scheduler iniciado
 * Running on http://0.0.0.0:5000
```

**Não aperta Ctrl+C!**

Aperta: `Ctrl+A` depois `Ctrl+D`

Volta ao terminal normal:
```bash
ubuntu@instance-20260618-001:~$
```

**Pronto!** App rodando 24h no servidor! 🎉

## Passo 24: Testa acessar remotamente

Abre navegador no seu PC:

```
http://140.238.123.456:5000
```

Deve aparecer a página de login do Bolão!

**Sucesso!** 🎉

---

# 📱 COMPARTILHAR COM AMIGOS

## Passo 25: Manda o link pro grupo

Copla esse texto e manda no WhatsApp/Telegram:

```
Ó galera! 🎉

Criei um bolão online da Copa 2026 que fica 24h ligado!

Entra aqui: http://140.238.123.456:5000

É só registrar com um username e senha, depois é só fazer seus palpites.

A gente vê o placar de todos em tempo real e quem acerta marca pontos:
- Placar exato = 3 pontos 🎯
- Só o resultado = 1 ponto ✓
- Erro = 0 pontos

Bora virar rico com a Copa! ⚽💰

O link funciona 24h. Podem entrar qualquer hora!
```

**Manda em:**
- WhatsApp
- Telegram
- Discord
- E-mail
- Onde quiser!

---

# ✅ CHECKLIST FINAL

- [ ] Python instalado
- [ ] Venv criado e ativado
- [ ] Dependências instaladas
- [ ] .env criado com API_KEY
- [ ] Jogos sincronizados (64 jogos)
- [ ] App funciona localmente
- [ ] Conta Oracle Cloud criada
- [ ] VM criada no Oracle
- [ ] IP do servidor obtido
- [ ] Porta 5000 aberta
- [ ] Projeto no servidor
- [ ] App rodando em background
- [ ] Link testado e funciona
- [ ] Link compartilhado com amigos

---

# 🆘 TROUBLESHOOTING

### "pip não encontrado"

Certifica que Python está instalado:
```bash
python --version
```

Deve mostrar algo como `Python 3.10.0`

### "Erro ao instalar dependências"

Tenta:
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### "FOOTBALL_DATA_KEY não encontrada"

1. Cria arquivo `.env` na raiz
2. Adiciona: `FOOTBALL_DATA_KEY=seu-token`
3. Salva
4. Reinicia o app

### "Conexão recusada" (ao tentar acessar remotamente)

1. Confere se a porta 5000 está aberta no Oracle
2. Confere o IP: é realmente `140.238.123.456`?
3. App ainda está rodando? (conecta via SSH e verifica)

### "Nenhum jogo encontrado"

Rode novamente:
```bash
python3 sync_api.py
```

---

# 🎓 PRÓXIMOS PASSOS

Depois que tudo funciona:

1. **Criar mais contas** - Seus amigos registram
2. **Fazer palpites** - Entram e chutas
3. **Ver ranking** - Acompanha em tempo real
4. **Resultados** - Sistema atualiza automaticamente a cada 30 min

---

# 📞 DÚVIDAS?

Se der erro, procura a mensagem de erro aqui ou em:
- `README.md` - Documentação geral
- `QUICK_START.md` - Setup rápido
- `SYNC_API.md` - Sincronização com API
- `RANKING.md` - Sistema de pontos

---

# 🎉 PRONTO!

Quando terminar:
- ✅ Você tem um bolão online
- ✅ Funciona 24h/7 dias
- ✅ Gratuito para sempre
- ✅ Amigos podem entrar quando quiser
- ✅ Sistema atualiza automaticamente

**Divirta-se na Copa!** ⚽💰

---

**Versão:** 3.0 - Guia Completo  
**Data:** Junho 2026  
**Tempo total:** ~1 hora  
**Dificuldade:** ⭐⭐ (tranquilo)
