"""
Script para adicionar jogos ao banco de dados.

Uso:
    python seed_jogos.py
"""

from app import app, db, Jogo
from datetime import datetime

# Lista de jogos exemplo (Copa do Mundo 2026)
JOGOS = [
    {'numero': 1, 'time1': 'Brasil', 'time2': 'Sérvia', 'data': datetime(2026, 6, 20, 14, 0)},
    {'numero': 2, 'time1': 'Alemanha', 'time2': 'Marrocos', 'data': datetime(2026, 6, 20, 17, 0)},
    {'numero': 3, 'time1': 'França', 'time2': 'Austrália', 'data': datetime(2026, 6, 21, 14, 0)},
    {'numero': 4, 'time1': 'Argentina', 'time2': 'Polônia', 'data': datetime(2026, 6, 21, 17, 0)},
    {'numero': 5, 'time1': 'Espanha', 'time2': 'Costa Rica', 'data': datetime(2026, 6, 22, 14, 0)},
    {'numero': 6, 'time1': 'Japão', 'time2': 'Alemanha', 'data': datetime(2026, 6, 23, 14, 0)},
]

def seed_jogos():
    """Adiciona jogos iniciais ao banco de dados"""
    with app.app_context():
        # Verifica se já tem jogos
        if Jogo.query.count() > 0:
            print('⚠️  Banco já tem jogos. Não vou adicionar duplicatas.')
            return
        
        try:
            for jogo_data in JOGOS:
                jogo = Jogo(
                    numero=jogo_data['numero'],
                    time1=jogo_data['time1'],
                    time2=jogo_data['time2'],
                    data_jogo=jogo_data['data']
                )
                db.session.add(jogo)
            
            db.session.commit()
            print(f'✅ {len(JOGOS)} jogos adicionados com sucesso!')
            
        except Exception as e:
            db.session.rollback()
            print(f'❌ Erro ao adicionar jogos: {e}')

if __name__ == '__main__':
    seed_jogos()
