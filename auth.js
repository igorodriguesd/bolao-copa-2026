// ==================== GERENCIAMENTO DE ABAS ====================

function initTabs() {
    const tabButtons = document.querySelectorAll('.tab-btn');
    const tabContents = document.querySelectorAll('.tab-content');
    
    tabButtons.forEach(button => {
        button.addEventListener('click', () => {
            const tab = button.getAttribute('data-tab');
            
            // Remove active de todos
            tabButtons.forEach(btn => btn.classList.remove('active'));
            tabContents.forEach(content => content.classList.remove('active'));
            
            // Adiciona active no clicado
            button.classList.add('active');
            document.getElementById(`${tab}Form`).classList.add('active');
        });
    });
}

// ==================== VALIDAÇÃO E SANITIZAÇÃO ====================

function sanitizarInput(input) {
    return input.trim();
}

function validarUsername(username) {
    if (!username || username.length < 3) {
        return { valido: false, erro: 'Username deve ter pelo menos 3 caracteres' };
    }
    if (!/^[a-zA-Z0-9_-]+$/.test(username)) {
        return { valido: false, erro: 'Username pode conter apenas letras, números, _ e -' };
    }
    return { valido: true };
}

function validarSenha(senha) {
    if (!senha || senha.length < 4) {
        return { valido: false, erro: 'Senha deve ter pelo menos 4 caracteres' };
    }
    return { valido: true };
}

// ==================== LOGIN ====================

function initLogin() {
    const loginForm = document.getElementById('loginForm');
    const loginError = document.getElementById('loginError');
    
    loginForm.addEventListener('submit', async (e) => {
        e.preventDefault();
        
        const username = sanitizarInput(
            document.getElementById('loginUsername').value
        );
        const senha = document.getElementById('loginPassword').value;
        
        // Validação
        const validUsername = validarUsername(username);
        if (!validUsername.valido) {
            mostrarErro(loginError, validUsername.erro);
            return;
        }
        
        const validSenha = validarSenha(senha);
        if (!validSenha.valido) {
            mostrarErro(loginError, validSenha.erro);
            return;
        }
        
        try {
            const response = await fetch('/login', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    username: username,
                    senha: senha
                })
            });
            
            const data = await response.json();
            
            if (response.ok) {
                window.location.href = '/dashboard';
            } else {
                mostrarErro(loginError, data.erro || 'Erro ao fazer login');
            }
        } catch (error) {
            mostrarErro(loginError, 'Erro ao conectar. Tente novamente.');
            console.error('Login error:', error);
        }
    });
}

// ==================== REGISTRO ====================

function initRegistro() {
    const registrarForm = document.getElementById('registrarForm');
    const registrarError = document.getElementById('registrarError');
    
    registrarForm.addEventListener('submit', async (e) => {
        e.preventDefault();
        
        const username = sanitizarInput(
            document.getElementById('registrarUsername').value
        );
        const senha = document.getElementById('registrarPassword').value;
        const senha2 = document.getElementById('registrarPassword2').value;
        
        // Validação
        const validUsername = validarUsername(username);
        if (!validUsername.valido) {
            mostrarErro(registrarError, validUsername.erro);
            return;
        }
        
        const validSenha = validarSenha(senha);
        if (!validSenha.valido) {
            mostrarErro(registrarError, validSenha.erro);
            return;
        }
        
        if (senha !== senha2) {
            mostrarErro(registrarError, 'As senhas não conferem');
            return;
        }
        
        try {
            const response = await fetch('/registrar', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json',
                },
                body: JSON.stringify({
                    username: username,
                    senha: senha
                })
            });
            
            const data = await response.json();
            
            if (response.ok) {
                // Sucesso - limpa form e mostra mensagem
                registrarForm.reset();
                mostrarSucesso(registrarError, 'Conta criada! Agora faça login.');
                
                // Troca pra aba de login após 2 segundos
                setTimeout(() => {
                    document.querySelector('[data-tab="login"]').click();
                }, 1500);
            } else {
                mostrarErro(registrarError, data.erro || 'Erro ao registrar');
            }
        } catch (error) {
            mostrarErro(registrarError, 'Erro ao conectar. Tente novamente.');
            console.error('Registro error:', error);
        }
    });
}

// ==================== UTILITÁRIOS DE MENSAGEM ====================

function mostrarErro(elemento, mensagem) {
    elemento.textContent = mensagem;
    elemento.classList.add('show');
}

function mostrarSucesso(elemento, mensagem) {
    elemento.textContent = mensagem;
    elemento.classList.add('show');
    elemento.style.color = 'var(--color-success)';
}

function limparMensagem(elemento) {
    elemento.textContent = '';
    elemento.classList.remove('show');
}

// ==================== INICIALIZAÇÃO ====================

document.addEventListener('DOMContentLoaded', () => {
    initTabs();
    initLogin();
    initRegistro();
});
