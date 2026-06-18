// ==================== ESTADO GLOBAL ====================

let estadoJogos = [];
let usuarioAtual = '';

// ==================== CARREGAR DADOS ====================

async function carregarDados() {
    try {
        // Carrega username
        const usernameSpan = document.getElementById('username');
        usuarioAtual = usernameSpan?.textContent || 'Usuário';
        
        // Carrega jogos e palpites
        await carregarJogos();
        
        // Carrega placar
        await carregarPlacar();
    } catch (error) {
        console.error('Erro ao carregar dados:', error);
    }
}

async function carregarJogos() {
    try {
        const response = await fetch('/api/jogos');
        
        if (response.status === 401) {
            window.location.href = '/';
            return;
        }
        
        if (!response.ok) throw new Error('Erro ao carregar jogos');
        
        estadoJogos = await response.json();
        renderJogos();
    } catch (error) {
        console.error('Erro ao carregar jogos:', error);
        mostrarErroGlobal('Erro ao carregar jogos');
    }
}

async function carregarPlacar() {
    try {
        const response = await fetch('/api/placar');
        
        if (!response.ok) throw new Error('Erro ao carregar placar');
        
        const placar = await response.json();
        renderPlacar(placar);
    } catch (error) {
        console.error('Erro ao carregar placar:', error);
    }
}

// ==================== RENDERIZAÇÃO DE JOGOS ====================

function renderJogos() {
    const jogosList = document.getElementById('jogosList');
    
    if (estadoJogos.length === 0) {
        jogosList.innerHTML = '<p class="info-msg">Nenhum jogo cadastrado</p>';
        return;
    }
    
    jogosList.innerHTML = estadoJogos.map(jogo => criarCartaoJogo(jogo)).join('');
    
    // Adiciona event listeners aos botões de palpite
    adicionarEventosJogos();
}

function criarCartaoJogo(jogo) {
    const dataFormatada = formatarData(jogo.data_jogo);
    
    // Status do resultado
    const statusResultado = jogo.resultado 
        ? `<span class="jogo-resultado">✓ ${jogo.placar || 'Finalizado'}</span>`
        : '';
    
    // Mostrar pontos conquistados
    const pontuacao = jogo.meus_pontos > 0 
        ? `<div class="pontuacao-jogo">+${jogo.meus_pontos} ${jogo.meus_pontos === 3 ? '🎯 Placar exato!' : '✓ Resultado'}</div>`
        : '';
    
    // Classe pra destaque visual
    const classeAcerto = jogo.acertei ? 'acertou' : '';
    
    return `
        <div class="jogo-card ${classeAcerto}">
            <div class="jogo-header">
                <span class="jogo-numero">Jogo #${jogo.numero}</span>
                ${statusResultado}
            </div>
            
            <div class="jogo-times">
                <span>${jogo.time1}</span>
                <span class="vs">vs</span>
                <span>${jogo.time2}</span>
            </div>
            
            <div style="font-size: var(--font-size-sm); color: var(--color-text-light); margin-bottom: var(--spacing-md);">
                ${dataFormatada}
            </div>
            
            <div class="jogo-palpite">
                <button class="palpite-btn ${jogo.meu_palpite === '1' ? 'selected' : ''}" 
                    data-jogo="${jogo.id}" 
                    data-resultado="1">
                    ${jogo.time1}
                </button>
                <button class="palpite-btn ${jogo.meu_palpite === 'X' ? 'selected' : ''}" 
                    data-jogo="${jogo.id}" 
                    data-resultado="X">
                    Empate
                </button>
                <button class="palpite-btn ${jogo.meu_palpite === '2' ? 'selected' : ''}" 
                    data-jogo="${jogo.id}" 
                    data-resultado="2">
                    ${jogo.time2}
                </button>
            </div>
            
            ${pontuacao}
        </div>
    `;
}

function adicionarEventosJogos() {
    const botoes = document.querySelectorAll('.palpite-btn');
    
    botoes.forEach(botao => {
        botao.addEventListener('click', async () => {
            const jogoId = botao.getAttribute('data-jogo');
            const resultado = botao.getAttribute('data-resultado');
            
            await salvarPalpite(jogoId, resultado);
        });
    });
}

// ==================== SALVAR PALPITE ====================

async function salvarPalpite(jogoId, resultado) {
    try {
        const response = await fetch('/api/palpites', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                jogo_id: parseInt(jogoId),
                resultado: resultado
            })
        });
        
        if (!response.ok) {
            const data = await response.json();
            throw new Error(data.erro || 'Erro ao salvar palpite');
        }
        
        // Atualiza estado local
        const jogo = estadoJogos.find(j => j.id === parseInt(jogoId));
        if (jogo) {
            jogo.meu_palpite = resultado;
        }
        
        // Re-renderiza
        renderJogos();
        
        // Atualiza placar
        await carregarPlacar();
        
    } catch (error) {
        console.error('Erro ao salvar palpite:', error);
        mostrarErroGlobal('Erro ao salvar palpite');
    }
}

// ==================== RENDERIZAÇÃO DO PLACAR ====================

function renderPlacar(placar) {
    const placarList = document.getElementById('placarList');
    
    if (placar.length === 0) {
        placarList.innerHTML = '<p class="info-msg">Nenhum placar disponível</p>';
        return;
    }
    
    placarList.innerHTML = placar.map((item, index) => `
        <div class="placar-item">
            <div>
                <div class="placar-nome">#${index + 1} ${item.username}</div>
                <div class="placar-detalhes">${item.total_acertos}/${item.total_palpites}</div>
            </div>
            <div class="placar-pontos">${item.pontos}</div>
        </div>
    `).join('');
}

// ==================== EVENT LISTENERS ====================

function initEventListeners() {
    // Botão de atualizar placar
    const refreshPlacar = document.getElementById('refreshPlacar');
    if (refreshPlacar) {
        refreshPlacar.addEventListener('click', carregarPlacar);
    }
}

// ==================== UTILITÁRIOS ====================

function formatarData(dataISO) {
    const data = new Date(dataISO);
    const opcoes = { 
        weekday: 'short', 
        year: 'numeric', 
        month: 'short', 
        day: 'numeric',
        hour: '2-digit',
        minute: '2-digit'
    };
    return data.toLocaleDateString('pt-BR', opcoes);
}

function mostrarErroGlobal(mensagem) {
    // Você pode implementar um toast/notificação aqui
    console.error(mensagem);
}

// ==================== AUTO-REFRESH ====================

function initAutoRefresh() {
    // Atualiza placar a cada 30 segundos
    setInterval(carregarPlacar, 30000);
}

// ==================== INICIALIZAÇÃO ====================

document.addEventListener('DOMContentLoaded', () => {
    carregarDados();
    initEventListeners();
    initAutoRefresh();
});
