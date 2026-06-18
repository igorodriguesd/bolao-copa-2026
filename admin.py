"""
admin.py - Ferramentas para gerenciar bolão e integrar com APIs de futebol

Opções de APIs:
1. football-data.org - Melhor opção, API gratuita
2. ESPN API - Sem chave, mas menos estruturado
3. API-FOOTBALL (RapidAPI) - Completa mas paga
4. Brasileiro API - Focada em campeonatos brasileiros
"""

from app import app, db, Jogo
from datetime import datetime
import requests

# ==================== OPÇÃO 1: football-data.org ====================

class FootballDataAPI:
    """
    API: football-data.org
    Docs: https://www.football-data.org/
    
    Grátis: 100 requests/dia
    Precisa: Registrar e gerar API KEY (gratuito)
    
    Exemplo de uso:
        api = FootballDataAPI('sua-api-key-aqui')
        resultado = api.obter_resultado_jogo(competicao_id, jogo_id)
    """
    
    def __init__(self, api_key):
        self.api_key = api_key
        self.base_url = 'https://api.football-data.org/v4'
        self.headers = {'X-Auth-Token': api_key}
    
    def obter_resultado_jogo(self, competicao, jogo_numero):
        """
        Obtém resultado de um jogo da competição
        
        competicao: 'WC' (Copa do Mundo 2026), 'CL' (Champions League), etc
        """
        try:
            url = f'{self.base_url}/competitions/{competicao}/matches'
            response = requests.get(url, headers=self.headers, timeout=10)
            
            if response.status_code != 200:
                return None
            
            matches = response.json().get('matches', [])
            
            for match in matches:
                # Procura o jogo pelo número
                if match.get('group') == f'MATCHDAY {jogo_numero}':
                    return {
                        'time1': match['homeTeam']['name'],
                        'time2': match['awayTeam']['name'],
                        'resultado': _converter_resultado(
                            match['score']['fullTime']['home'],
                            match['score']['fullTime']['away']
                        ),
                        'placar': f"{match['score']['fullTime']['home']}-{match['score']['fullTime']['away']}",
                        'status': match['status']
                    }
            
            return None
        
        except Exception as e:
            print(f'Erro ao conectar football-data.org: {e}')
            return None
    
    def listar_jogos(self, competicao):
        """Lista todos os jogos de uma competição"""
        try:
            url = f'{self.base_url}/competitions/{competicao}/matches'
            response = requests.get(url, headers=self.headers, timeout=10)
            
            if response.status_code != 200:
                return []
            
            return response.json().get('matches', [])
        
        except Exception as e:
            print(f'Erro ao listar jogos: {e}')
            return []

# ==================== OPÇÃO 2: ESPN API ====================

class EspnAPI:
    """
    API: ESPN (sem chave necessária)
    Docs: https://www.espn.com/
    
    Grátis: Sem limite oficial
    Precisa: Nada
    
    Exemplo de uso:
        api = EspnAPI()
        resultado = api.obter_resultado_brasileiro('SAO', jogo_id)
    """
    
    def __init__(self):
        self.base_url = 'https://www.espnapi.com'
    
    def obter_resultado_brasileiro(self, time_sigla, jogo_id):
        """
        Busca resultado de jogo do time brasileiro
        Experimental - pode não funcionar sem scraping
        """
        try:
            # Este é um exemplo - ESPN não tem API aberta oficial
            # Você precisaria de web scraping
            print('ESPN requer web scraping. Use football-data.org')
            return None
        except Exception as e:
            print(f'Erro ESPN: {e}')
            return None

# ==================== OPÇÃO 3: API-FOOTBALL (RapidAPI) ====================

class ApiFootballRapid:
    """
    API: API-Football via RapidAPI
    Docs: https://rapidapi.com/api-sports/api/api-football
    
    Grátis: 100 requests/dia
    Precisa: Registrar em RapidAPI e gerar chave
    Custo: ~$50/mês pra uso sem limites
    
    Exemplo de uso:
        api = ApiFootballRapid('sua-chave-rapidapi')
        resultado = api.obter_resultado(fixture_id)
    """
    
    def __init__(self, api_key):
        self.api_key = api_key
        self.base_url = 'https://api-football-v1.p.rapidapi.com/v3'
    
    def obter_resultado(self, fixture_id):
        """Obtém resultado de um fixture (jogo)"""
        try:
            url = f'{self.base_url}/fixtures'
            headers = {
                'x-rapidapi-key': self.api_key,
                'x-rapidapi-host': 'api-football-v1.p.rapidapi.com'
            }
            params = {'id': fixture_id}
            
            response = requests.get(url, headers=headers, params=params, timeout=10)
            
            if response.status_code != 200:
                return None
            
            fixture = response.json()['response'][0]
            
            return {
                'time1': fixture['teams']['home']['name'],
                'time2': fixture['teams']['away']['name'],
                'resultado': _converter_resultado(
                    fixture['goals']['home'],
                    fixture['goals']['away']
                ),
                'placar': f"{fixture['goals']['home']}-{fixture['goals']['away']}",
                'status': fixture['fixture']['status']['short']
            }
        
        except Exception as e:
            print(f'Erro API-Football: {e}')
            return None

# ==================== UTILITÁRIOS ====================

def _converter_resultado(gols_time1, gols_time2):
    """Converte placar em resultado (1, X ou 2)"""
    if gols_time1 is None or gols_time2 is None:
        return None
    
    if gols_time1 > gols_time2:
        return '1'
    elif gols_time1 < gols_time2:
        return '2'
    else:
        return 'X'

def atualizar_resultado_jogo(jogo_id, resultado, placar):
    """
    Função auxiliar pra atualizar resultado no banco
    
    Uso:
        atualizar_resultado_jogo(jogo_id=1, resultado='1', placar='2-1')
    """
    with app.app_context():
        jogo = Jogo.query.get(jogo_id)
        
        if not jogo:
            print('Jogo não encontrado')
            return False
        
        jogo.resultado = resultado
        jogo.placar = placar
        
        # Parse do placar
        try:
            parts = placar.split('-')
            jogo.gols_time1 = int(parts[0])
            jogo.gols_time2 = int(parts[1])
        except:
            pass
        
        # Recalcula pontos
        for palpite in jogo.palpites:
            palpite.calcular_pontos(resultado, placar)
        
        db.session.commit()
        print(f'✅ Jogo #{jogo.numero} atualizado: {placar}')
        
        return True

# ==================== EXEMPLO DE USO ====================

if __name__ == '__main__':
    # Exemplo 1: Usar football-data.org
    """
    api = FootballDataAPI('sua-api-key-gratis-aqui')
    
    # Obter resultado de um jogo
    resultado = api.obter_resultado_jogo('WC', 1)
    
    if resultado:
        print(f"Resultado: {resultado}")
        atualizar_resultado_jogo(
            jogo_id=1,
            resultado=resultado['resultado'],
            placar=resultado['placar']
        )
    """
    
    # Exemplo 2: Atualizar manualmente (sem API)
    atualizar_resultado_jogo(jogo_id=1, resultado='1', placar='2-1')
