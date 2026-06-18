"""
sync_api.py - Sincronização automática com football-data.org

Este script:
1. Busca todos os jogos da Copa 2026 na API
2. Popula o banco de dados com os jogos
3. Atualiza resultados conforme a copa avança
4. Roda periodicamente em background

Setup:
1. Registre em: https://www.football-data.org/
2. Copie sua API KEY
3. Defina em .env: FOOTBALL_DATA_KEY=sua-chave-aqui
4. Execute: python sync_api.py
"""

import requests
import os
from datetime import datetime
from dotenv import load_dotenv
from app import app, db, Jogo, Palpite

load_dotenv()

API_KEY = os.getenv('FOOTBALL_DATA_KEY', '')
BASE_URL = 'https://api.football-data.org/v4'
COMPETICAO = 'WC'  # Copa do Mundo 2026

class SyncAPI:
    def __init__(self, api_key):
        self.api_key = api_key
        self.headers = {'X-Auth-Token': api_key}
        self.base_url = BASE_URL
    
    def testar_conexao(self):
        """Testa se a API KEY é válida"""
        try:
            response = requests.get(
                f'{self.base_url}/competitions/{COMPETICAO}',
                headers=self.headers,
                timeout=10
            )
            
            if response.status_code == 200:
                print('✅ Conexão com API estabelecida!')
                return True
            elif response.status_code == 403:
                print('❌ API KEY inválida')
                return False
            else:
                print(f'❌ Erro: {response.status_code}')
                return False
        
        except Exception as e:
            print(f'❌ Erro ao conectar: {e}')
            return False
    
    def obter_jogos(self):
        """Obtém todos os jogos da Copa 2026"""
        try:
            response = requests.get(
                f'{self.base_url}/competitions/{COMPETICAO}/matches',
                headers=self.headers,
                timeout=10
            )
            
            if response.status_code != 200:
                print(f'❌ Erro ao buscar jogos: {response.status_code}')
                return []
            
            return response.json().get('matches', [])
        
        except Exception as e:
            print(f'❌ Erro ao buscar jogos: {e}')
            return []
    
    def sincronizar_jogos(self):
        """
        Sincroniza todos os jogos da API com o banco de dados
        Cria novos jogos e atualiza os existentes
        """
        print('\n🔄 Sincronizando jogos...')
        
        jogos_api = self.obter_jogos()
        
        if not jogos_api:
            print('❌ Nenhum jogo encontrado na API')
            return 0
        
        with app.app_context():
            novos = 0
            atualizados = 0
            
            for match in jogos_api:
                try:
                    # Extrai dados do match
                    numero_jogo = self._extrair_numero_jogo(match)
                    time1 = match['homeTeam']['name']
                    time2 = match['awayTeam']['name']
                    data_jogo = datetime.fromisoformat(match['utcDate'].replace('Z', '+00:00'))
                    
                    # Procura jogo no banco
                    jogo = Jogo.query.filter_by(numero=numero_jogo).first()
                    
                    if not jogo:
                        # Cria novo jogo
                        jogo = Jogo(
                            numero=numero_jogo,
                            time1=time1,
                            time2=time2,
                            data_jogo=data_jogo
                        )
                        db.session.add(jogo)
                        novos += 1
                    else:
                        # Atualiza dados do jogo existente
                        jogo.time1 = time1
                        jogo.time2 = time2
                        jogo.data_jogo = data_jogo
                        atualizados += 1
                    
                    # Atualiza resultado se jogo terminou
                    if match['status'] in ['FINISHED', 'LIVE'] and match['score']['fullTime']['home'] is not None:
                        gols_time1 = match['score']['fullTime']['home']
                        gols_time2 = match['score']['fullTime']['away']
                        
                        resultado = self._calcular_resultado(gols_time1, gols_time2)
                        placar = f"{gols_time1}-{gols_time2}"
                        
                        if jogo.resultado != resultado:
                            jogo.resultado = resultado
                            jogo.placar = placar
                            jogo.gols_time1 = gols_time1
                            jogo.gols_time2 = gols_time2
                            
                            # Recalcula pontos de todos os palpites
                            for palpite in jogo.palpites:
                                palpite.calcular_pontos(resultado, placar)
                            
                            print(f"  ✅ Jogo #{numero_jogo}: {placar}")
                
                except Exception as e:
                    print(f"  ⚠️  Erro ao processar jogo: {e}")
                    continue
            
            db.session.commit()
            
            print(f'\n✅ Sincronização concluída!')
            print(f'  📝 Novos jogos: {novos}')
            print(f'  🔄 Atualizados: {atualizados}')
            
            return novos + atualizados
    
    @staticmethod
    def _extrair_numero_jogo(match):
        """Extrai número do jogo da resposta da API"""
        try:
            # Tenta extrair do group (ex: 'MATCHDAY 1')
            group = match.get('group', '')
            if 'MATCHDAY' in group:
                return int(group.split()[-1])
            
            # Fallback: usa o ID da API
            return int(match['id'])
        except:
            return match['id']
    
    @staticmethod
    def _calcular_resultado(gols_time1, gols_time2):
        """Converte gols em resultado (1, X, 2)"""
        if gols_time1 > gols_time2:
            return '1'
        elif gols_time1 < gols_time2:
            return '2'
        else:
            return 'X'

# ==================== MAIN ====================

def main():
    """Executa sincronização"""
    
    if not API_KEY:
        print('❌ FOOTBALL_DATA_KEY não encontrada em .env')
        print('\nPara usar este script:')
        print('1. Registre em https://www.football-data.org/')
        print('2. Copie sua API KEY')
        print('3. Crie arquivo .env com: FOOTBALL_DATA_KEY=sua-chave-aqui')
        print('4. Execute: python sync_api.py')
        return
    
    sync = SyncAPI(API_KEY)
    
    # Testa conexão
    if not sync.testar_conexao():
        return
    
    # Sincroniza jogos
    sync.sincronizar_jogos()

if __name__ == '__main__':
    main()
