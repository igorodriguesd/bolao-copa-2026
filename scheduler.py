"""
scheduler.py - Atualiza resultados automaticamente a cada 30 minutos

Este arquivo é importado pelo app.py e roda em background,
sincronizando com a API periodicamente.
"""

from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.triggers.interval import IntervalTrigger
import os
from dotenv import load_dotenv
from sync_api import SyncAPI

load_dotenv()

scheduler = BackgroundScheduler()
API_KEY = os.getenv('FOOTBALL_DATA_KEY', '')

def atualizar_resultados():
    """Função que roda a cada 30 minutos"""
    if not API_KEY:
        print('⚠️  FOOTBALL_DATA_KEY não configurada. Auto-update desativado.')
        return
    
    try:
        sync = SyncAPI(API_KEY)
        print('\n⏰ Verificando novos resultados...')
        sync.sincronizar_jogos()
    except Exception as e:
        print(f'❌ Erro na atualização automática: {e}')

def iniciar_scheduler():
    """Inicia o scheduler em background"""
    if not scheduler.running:
        # Roda a cada 30 minutos
        scheduler.add_job(
            atualizar_resultados,
            trigger=IntervalTrigger(minutes=30),
            id='atualizar_resultados',
            name='Atualização de resultados',
            replace_existing=True
        )
        scheduler.start()
        print('✅ Scheduler iniciado - Atualiza a cada 30 minutos')

def parar_scheduler():
    """Para o scheduler"""
    if scheduler.running:
        scheduler.shutdown()
        print('⏹️  Scheduler parado')
