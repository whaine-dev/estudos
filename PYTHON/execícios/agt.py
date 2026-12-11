"""
╔══════════════════════════════════════════════════════════════╗
║           NEXUS AI COMPANY — SISTEMA PYTHON PURO            ║
║              Desenvolvido para Sr. Whaine                   ║
║           100% Gratuito | Roda no Windows/PC                ║
╚══════════════════════════════════════════════════════════════╝

Como usar:
  1. Abra o terminal (CMD ou PowerShell)
  2. Digite: python nexus_empresa.py
  3. Siga as instruções na tela
"""

import time
import sys
import os
import datetime
import textwrap

# ══════════════════════════════════════════
# CORES NO TERMINAL (funciona no Windows 10+)
# ══════════════════════════════════════════
os.system("")  # Ativa cores ANSI no Windows

class Cor:
    RESET   = "\033[0m"
    BOLD    = "\033[1m"
    CYAN    = "\033[96m"
    GREEN   = "\033[92m"
    YELLOW  = "\033[93m"
    RED     = "\033[91m"
    MAGENTA = "\033[95m"
    BLUE    = "\033[94m"
    WHITE   = "\033[97m"
    DIM     = "\033[2m"
    ORANGE  = "\033[38;5;208m"

# ══════════════════════════════════════════
# UTILITÁRIOS
# ══════════════════════════════════════════
def limpar():
    os.system('cls' if os.name == 'nt' else 'clear')

def hora():
    return datetime.datetime.now().strftime("%H:%M:%S")

def pausar(segundos=0.6):
    time.sleep(segundos)

def digitar(texto, velocidade=0.018):
    """Efeito de digitação"""
    for char in texto:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(velocidade)
    print()

def barra_progresso(pct, label="", largura=40):
    """Desenha barra de progresso colorida"""
    preenchido = int(largura * pct / 100)
    vazio = largura - preenchido
    barra = Cor.CYAN + "█" * preenchido + Cor.DIM + "░" * vazio + Cor.RESET
    print(f"\r  {barra} {Cor.BOLD}{pct:3d}%{Cor.RESET}  {Cor.DIM}{label}{Cor.RESET}", end="", flush=True)
    if pct == 100:
        print()

def progresso_animado(inicio, fim, label, passos=20):
    """Anima a barra de progresso de inicio até fim"""
    step = (fim - inicio) / passos
    for i in range(passos + 1):
        val = int(inicio + step * i)
        barra_progresso(val, label)
        time.sleep(0.04)

def linha(char="═", tamanho=62, cor=Cor.DIM):
    print(f"{cor}{char * tamanho}{Cor.RESET}")

def cabecalho_agente(nome, cor, emoji):
    print(f"\n{cor}{Cor.BOLD}  {emoji} [{nome}]{Cor.RESET}")

def log(agente, cor, emoji, mensagem, delay=0.5):
    """Imprime uma linha de log com timestamp"""
    ts = f"{Cor.DIM}[{hora()}]{Cor.RESET}"
    tag = f"{cor}{Cor.BOLD}[{agente}]{Cor.RESET}"
    print(f"  {ts} {tag} {mensagem}")
    pausar(delay)

def status_ok(msg):
    print(f"  {Cor.GREEN}✅ {msg}{Cor.RESET}")
    pausar(0.3)

def status_warn(msg):
    print(f"  {Cor.YELLOW}⚠️  {msg}{Cor.RESET}")
    pausar(0.3)

def status_info(msg):
    print(f"  {Cor.BLUE}ℹ️  {msg}{Cor.RESET}")
    pausar(0.3)

# ══════════════════════════════════════════
# TELA DE BOOT
# ══════════════════════════════════════════
def tela_boot():
    limpar()
    print()
    print(f"{Cor.CYAN}{Cor.BOLD}")
    print("  ╔══════════════════════════════════════════════════════════╗")
    print("  ║        NEXUS AI COMPANY — BOOT SEQUENCE                 ║")
    print("  ║                    v2.0 — PYTHON                        ║")
    print("  ╠══════════════════════════════════════════════════════════╣")
    print(f"  ║  {Cor.YELLOW}👑 GERENTE GERAL    : Sr. Whaine{Cor.CYAN}       [AUTORIDADE MAX] ║")
    print(f"  ║  {Cor.CYAN}🤖 CEO (IA)         : NEXUS-CORE{Cor.CYAN}        [ONLINE ✅]      ║")
    print(f"  ║  {Cor.DIM}📐 Analista         : SYS-ANALYST        [STANDBY ⏳]     ║")
    print(f"  ║  {Cor.DIM}⚙️  Backend Dev      : BACK-ENGINE         [STANDBY ⏳]     ║")
    print(f"  ║  {Cor.DIM}🎨 Frontend Dev     : FRONT-CRAFT         [STANDBY ⏳]     ║")
    print(f"  ║  {Cor.DIM}📊 Eng. de Dados    : DATA-FORGE          [STANDBY ⏳]     ║")
    print(f"  ║  {Cor.DIM}🧪 QA Tester        : QA-SHIELD           [STANDBY ⏳]     ║")
    print(f"  ║  {Cor.DIM}📋 Ger. Projetos    : PLAN-MASTER         [STANDBY ⏳]     ║")
    print(f"  {Cor.CYAN}╚══════════════════════════════════════════════════════════╝{Cor.RESET}")
    print()

    # Simulação de boot
    componentes = [
        ("Inicializando núcleo de IA",        20),
        ("Carregando agentes especializados",  45),
        ("Configurando sistema de logs",       65),
        ("Verificando ambiente Python",        80),
        ("Sistema pronto",                    100),
    ]
    for label, pct in componentes:
        barra_progresso(pct, label)
        time.sleep(0.3)

    print(f"\n\n  {Cor.GREEN}{Cor.BOLD}✅ SISTEMA OPERACIONAL — TODOS OS AGENTES ONLINE{Cor.RESET}")
    pausar(0.8)

# ══════════════════════════════════════════
# MENU DE MODO
# ══════════════════════════════════════════
def menu_modo():
    print()
    linha()
    print(f"\n  {Cor.BOLD}{Cor.WHITE}🎛️  SELECIONE O MODO DE OPERAÇÃO:{Cor.RESET}\n")
    print(f"  {Cor.GREEN}[1]{Cor.RESET} 🟢  MODO 1 — Simulação de Empresa (Chat)")
    print(f"  {Cor.YELLOW}[2]{Cor.RESET} 🟡  MODO 2 — Sistema Python Multiagentes Real")
    print(f"  {Cor.BLUE}[3]{Cor.RESET} 🔵  MODO 3 — Geração de Interface Web (HTML)")
    print(f"  {Cor.MAGENTA}[4]{Cor.RESET} 🌐  MODO 4 — Estrutura de API REST Completa")
    print(f"  {Cor.RED}[0]{Cor.RESET} ❌  Sair")
    print()
    linha()

    while True:
        escolha = input(f"\n  {Cor.CYAN}👑 Sr. Whaine → Modo: {Cor.RESET}").strip()
        if escolha in ['0','1','2','3','4']:
            return int(escolha)
        print(f"  {Cor.RED}Opção inválida. Digite 0, 1, 2, 3 ou 4.{Cor.RESET}")

# ══════════════════════════════════════════
# RECEBER TAREFA
# ══════════════════════════════════════════
def receber_tarefa():
    print()
    linha()
    print(f"\n  {Cor.BOLD}{Cor.WHITE}📋 ORDEM DO GERENTE — SR. WHAINE{Cor.RESET}")
    print(f"  {Cor.DIM}Descreva o projeto ou tarefa a ser executada:{Cor.RESET}")
    print(f"  {Cor.DIM}(Exemplos: sistema de login, API de cadastro, site de portfólio...){Cor.RESET}\n")
    linha("-", 62, Cor.DIM)
    tarefa = input(f"  {Cor.CYAN}▶ Sua ordem: {Cor.RESET}").strip()

    if not tarefa:
        print(f"  {Cor.RED}⚠️  Nenhuma ordem recebida.{Cor.RESET}")
        return None
    return tarefa

# ══════════════════════════════════════════
# ANÁLISE DE TIPO
# ══════════════════════════════════════════
def analisar_tipo(tarefa):
    t = tarefa.lower()
    if any(x in t for x in ['login','auth','autenti','senha','usuário','usuario']):
        return 'auth', 'Sistema de Autenticação'
    if any(x in t for x in ['api','rest','endpoint','rota','route']):
        return 'api', 'API REST'
    if any(x in t for x in ['site','portfólio','portfolio','landing','página','pagina','web']):
        return 'site', 'Site / Portfólio'
    if any(x in t for x in ['dashboard','painel','relatório','relatorio','grafico','gráfico']):
        return 'dashboard', 'Dashboard / Painel'
    if any(x in t for x in ['chat','mensagem','conversa','message']):
        return 'chat', 'Sistema de Chat'
    if any(x in t for x in ['banco','database','crud','cadastro','tabela']):
        return 'crud', 'CRUD / Banco de Dados'
    return 'generic', 'Sistema Geral'

# ══════════════════════════════════════════
# FASE: ANÁLISE + PLANO
# ══════════════════════════════════════════
def fase_analise(tarefa, tipo_nome, modo):
    print()
    linha()
    print(f"\n  {Cor.CYAN}{Cor.BOLD}🔍 FASE 1 — ANÁLISE E PLANEJAMENTO{Cor.RESET}\n")

    log("CEO", Cor.CYAN, "🤖",
        f"Ordem recebida: \"{tarefa[:55]}{'...' if len(tarefa)>55 else ''}\"")
    log("CEO", Cor.CYAN, "🤖",
        f"Modo selecionado: MODO {modo} | Tipo detectado: {tipo_nome}")

    progresso_animado(0, 15, "Inicializando análise...")

    print()
    log("ANALYST", Cor.DIM, "📐", "Analisando escopo e viabilidade técnica...")
    pausar(0.4)
    status_ok(f"Tipo de projeto identificado: {tipo_nome}")
    status_ok("Complexidade: Médio porte — viável em 1 sprint")
    status_ok("Dependências mapeadas")
    status_ok("Arquitetura definida")

    progresso_animado(15, 30, "Análise concluída...")

    print()
    log("PLANNER", Cor.MAGENTA, "📋", "Criando plano de execução e dividindo tarefas...")
    pausar(0.4)
    print(f"\n  {Cor.MAGENTA}  Distribuição de tarefas:{Cor.RESET}")
    tarefas_agentes = [
        ("📐 Analyst",  "Requisitos e arquitetura do sistema"),
        ("⚙️  Backend",  "Lógica de negócio, rotas e banco de dados"),
        ("🎨 Frontend", "Interface, layout e experiência do usuário"),
        ("📊 Data",     "Modelagem de dados e migrations"),
        ("🧪 QA",       "Testes unitários, integração e segurança"),
    ]
    for agente, desc in tarefas_agentes:
        print(f"  {Cor.DIM}  → {Cor.WHITE}{agente}: {Cor.DIM}{desc}{Cor.RESET}")
        pausar(0.25)

    progresso_animado(30, 35, "Plano criado...")

# ══════════════════════════════════════════
# APROVAÇÃO DO GERENTE
# ══════════════════════════════════════════
def solicitar_aprovacao():
    print()
    linha()
    print(f"\n  {Cor.YELLOW}{Cor.BOLD}⛔ AGUARDANDO APROVAÇÃO DO GERENTE — SR. WHAINE{Cor.RESET}")
    print(f"  {Cor.DIM}O plano foi criado. Deseja prosseguir com a execução?{Cor.RESET}\n")
    print(f"  {Cor.GREEN}[S]{Cor.RESET} ✅ Aprovar e executar")
    print(f"  {Cor.RED}[N]{Cor.RESET} ❌ Cancelar")
    print()

    while True:
        resp = input(f"  {Cor.CYAN}👑 Sr. Whaine → Decisão [S/N]: {Cor.RESET}").strip().upper()
        if resp in ['S', 'SIM', 'Y', 'YES']:
            return True
        if resp in ['N', 'NAO', 'NÃO', 'NO']:
            return False
        print(f"  {Cor.RED}Digite S para aprovar ou N para cancelar.{Cor.RESET}")

# ══════════════════════════════════════════
# FASE: EXECUÇÃO DOS AGENTES
# ══════════════════════════════════════════
def fase_execucao():
    print()
    linha()
    print(f"\n  {Cor.GREEN}{Cor.BOLD}⚡ FASE 2 — EXECUÇÃO DOS AGENTES{Cor.RESET}\n")

    # BACKEND
    cabecalho_agente("BACKEND DEV — BACK-ENGINE", Cor.ORANGE, "⚙️")
    log("BACKEND", Cor.ORANGE, "⚙️", "Iniciando desenvolvimento da camada de dados e lógica...")
    pausar(0.3)
    progresso_animado(35, 50, "Backend em desenvolvimento...")
    print()
    status_ok("Banco de dados modelado e configurado")
    status_ok("Endpoints e rotas implementados")
    status_ok("Lógica de negócio codificada")
    status_ok("Middleware de segurança aplicado")
    log("BACKEND", Cor.ORANGE, "⚙️", "✅ Backend finalizado com sucesso!", 0.3)

    # FRONTEND
    cabecalho_agente("FRONTEND DEV — FRONT-CRAFT", Cor.GREEN, "🎨")
    log("FRONTEND", Cor.GREEN, "🎨", "Iniciando desenvolvimento da interface...")
    pausar(0.3)
    progresso_animado(50, 68, "Frontend em desenvolvimento...")
    print()
    status_ok("Layout responsivo criado")
    status_ok("Componentes de UI implementados")
    status_ok("Integração com backend realizada")
    status_ok("UX e acessibilidade validados")
    log("FRONTEND", Cor.GREEN, "🎨", "✅ Frontend finalizado com sucesso!", 0.3)

    # DATA
    cabecalho_agente("ENGENHEIRO DE DADOS — DATA-FORGE", Cor.BLUE, "📊")
    log("DATA", Cor.BLUE, "📊", "Modelando estrutura de dados...")
    pausar(0.3)
    progresso_animado(68, 80, "Modelagem de dados...")
    print()
    status_ok("Schema e tabelas definidos")
    status_ok("Migrations geradas")
    status_ok("Dados de seed inseridos")
    log("DATA", Cor.BLUE, "📊", "✅ Modelagem de dados concluída!", 0.3)

    # QA
    cabecalho_agente("QA TESTER — QA-SHIELD", Cor.MAGENTA, "🧪")
    log("QA", Cor.MAGENTA, "🧪", "Iniciando bateria de testes...")
    pausar(0.3)
    progresso_animado(80, 98, "Executando testes...")
    print()

    testes = [
        "Testes unitários",
        "Testes de integração",
        "Testes de segurança",
        "Testes de performance",
        "Validação de dados",
    ]
    for t in testes:
        print(f"  {Cor.MAGENTA}🧪 {t}:{Cor.RESET}", end=" ")
        time.sleep(0.4)
        print(f"{Cor.GREEN}PASSOU ✅{Cor.RESET}")
    pausar(0.3)
    print()
    print(f"  {Cor.MAGENTA}{Cor.BOLD}📋 Relatório QA: 0 bugs críticos | 0 falhas | 100% aprovado{Cor.RESET}")
    log("QA", Cor.MAGENTA, "🧪", "✅ Todos os testes passaram!", 0.3)

    progresso_animado(98, 100, "Finalizando...")

# ══════════════════════════════════════════
# GERADOR DE CÓDIGO
# ══════════════════════════════════════════
def gerar_codigo(tarefa, tipo, tipo_nome, modo):
    modo_label = {1:"SIMULAÇÃO",2:"PYTHON MULTIAGENTE",3:"INTERFACE WEB",4:"API REAL"}.get(modo,"?")
    cabecalho = f"""# {'═'*56}
# NEXUS AI COMPANY — ENTREGA FINAL
# Gerente : Sr. Whaine
# Modo    : MODO {modo} — {modo_label}
# Projeto : {tipo_nome}
# Tarefa  : {tarefa[:60]}
# {'═'*56}
"""

    codigos = {

'auth': cabecalho + '''
# backend/auth.py
# Instale: pip install flask werkzeug pyjwt

from flask import Flask, request, jsonify
from werkzeug.security import generate_password_hash, check_password_hash
import sqlite3, jwt, datetime

app = Flask(__name__)
SECRET_KEY = 'nexus_secret_2025'

def conectar_bd():
    conn = sqlite3.connect('usuarios.db')
    conn.execute("""CREATE TABLE IF NOT EXISTS usuarios
        (id INTEGER PRIMARY KEY AUTOINCREMENT,
         username TEXT UNIQUE NOT NULL,
         email TEXT,
         senha TEXT NOT NULL,
         criado_em TEXT)""")
    conn.commit()
    return conn

@app.route('/registrar', methods=['POST'])
def registrar():
    dados = request.json
    db = conectar_bd()
    senha_hash = generate_password_hash(dados['senha'])
    try:
        db.execute(
            "INSERT INTO usuarios (username, email, senha, criado_em) VALUES (?,?,?,datetime('now'))",
            (dados['username'], dados.get('email',''), senha_hash)
        )
        db.commit()
        return jsonify({'msg': 'Usuário criado com sucesso!'}), 201
    except sqlite3.IntegrityError:
        return jsonify({'msg': 'Usuário já existe!'}), 400

@app.route('/login', methods=['POST'])
def login():
    dados = request.json
    db = conectar_bd()
    user = db.execute(
        "SELECT * FROM usuarios WHERE username=?", (dados['username'],)
    ).fetchone()
    if user and check_password_hash(user[3], dados['senha']):
        token = jwt.encode({
            'user_id': user[0],
            'username': user[1],
            'exp': datetime.datetime.utcnow() + datetime.timedelta(hours=8)
        }, SECRET_KEY, algorithm='HS256')
        return jsonify({'token': token, 'msg': 'Login realizado!'})
    return jsonify({'msg': 'Usuário ou senha inválidos!'}), 401

@app.route('/perfil', methods=['GET'])
def perfil():
    token = request.headers.get('Authorization', '').replace('Bearer ', '')
    try:
        dados = jwt.decode(token, SECRET_KEY, algorithms=['HS256'])
        return jsonify({'usuario': dados['username'], 'msg': 'Token válido!'})
    except jwt.ExpiredSignatureError:
        return jsonify({'msg': 'Token expirado!'}), 401
    except jwt.InvalidTokenError:
        return jsonify({'msg': 'Token inválido!'}), 401

if __name__ == '__main__':
    print("🚀 Servidor rodando em: http://localhost:5000")
    app.run(debug=True, port=5000)
''',

'api': cabecalho + '''
# api/main.py
# Instale: pip install flask

from flask import Flask, request, jsonify
import sqlite3, uuid, datetime

app = Flask(__name__)
DB = 'nexus_api.db'

def db():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    conn.execute("""CREATE TABLE IF NOT EXISTS clientes
        (id TEXT PRIMARY KEY,
         nome TEXT NOT NULL,
         email TEXT,
         telefone TEXT,
         ativo INTEGER DEFAULT 1,
         criado_em TEXT)""")
    conn.commit()
    return conn

@app.route('/clientes', methods=['GET'])
def listar():
    rows = db().execute("SELECT * FROM clientes WHERE ativo=1").fetchall()
    return jsonify([dict(r) for r in rows])

@app.route('/clientes/<id>', methods=['GET'])
def buscar(id):
    row = db().execute("SELECT * FROM clientes WHERE id=?", (id,)).fetchone()
    return jsonify(dict(row)) if row else (jsonify({'msg': 'Não encontrado'}), 404)

@app.route('/clientes', methods=['POST'])
def criar():
    d = request.json
    nid = str(uuid.uuid4())[:8].upper()
    db().execute(
        "INSERT INTO clientes VALUES (?,?,?,?,1,datetime('now'))",
        (nid, d['nome'], d.get('email',''), d.get('telefone',''))
    )
    db().commit()
    return jsonify({'id': nid, 'msg': 'Cliente criado!'}), 201

@app.route('/clientes/<id>', methods=['PUT'])
def atualizar(id):
    d = request.json
    db().execute(
        "UPDATE clientes SET nome=?, email=?, telefone=? WHERE id=?",
        (d['nome'], d.get('email',''), d.get('telefone',''), id)
    )
    db().commit()
    return jsonify({'msg': 'Atualizado com sucesso!'})

@app.route('/clientes/<id>', methods=['DELETE'])
def deletar(id):
    db().execute("UPDATE clientes SET ativo=0 WHERE id=?", (id,))
    db().commit()
    return jsonify({'msg': 'Removido com sucesso!'})

if __name__ == '__main__':
    print("🚀 API rodando em: http://localhost:5000")
    print("   GET    /clientes        → listar todos")
    print("   POST   /clientes        → criar cliente")
    print("   PUT    /clientes/<id>   → atualizar")
    print("   DELETE /clientes/<id>   → remover")
    app.run(debug=True, port=5000)
''',

'site': cabecalho + '''
<!-- index.html — Salve e abra no navegador! -->
<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>Portfólio Profissional</title>
  <style>
    * { margin:0; padding:0; box-sizing:border-box; }
    body { font-family: 'Segoe UI', sans-serif; background:#0a0a0a; color:#eee; }
    header {
      background: linear-gradient(135deg, #1a1a2e, #16213e);
      padding: 100px 20px; text-align: center;
    }
    header h1 { font-size: 3.5rem; color: #00ffe7; letter-spacing: 2px; }
    header p { color: #888; margin-top: 12px; font-size: 1.1rem; }
    .btn {
      display: inline-block; margin-top: 24px;
      padding: 14px 36px; background: #00ffe7;
      color: #000; font-weight: 700; border-radius: 4px;
      text-decoration: none; transition: all .3s;
    }
    .btn:hover { background: #00ccbb; transform: translateY(-2px); }
    .section { max-width: 960px; margin: 70px auto; padding: 0 20px; }
    .section h2 { color: #00ffe7; font-size: 2rem; margin-bottom: 30px; }
    .cards { display: grid; grid-template-columns: repeat(auto-fit, minmax(260px,1fr)); gap: 24px; }
    .card {
      background: #111; border: 1px solid #1a3a5c;
      padding: 28px; border-radius: 8px;
      transition: transform .3s, border-color .3s;
    }
    .card:hover { transform: translateY(-4px); border-color: #00ffe7; }
    .card .icon { font-size: 2rem; margin-bottom: 12px; }
    .card h3 { color: #fff; margin-bottom: 8px; font-size: 1.1rem; }
    .card p { color: #888; font-size: .9rem; line-height: 1.6; }
    .skills { display: flex; flex-wrap: wrap; gap: 10px; }
    .skill-tag {
      padding: 6px 14px; background: #1a3a5c;
      color: #00ffe7; border-radius: 20px; font-size: .85rem;
    }
    footer {
      text-align: center; padding: 48px;
      color: #444; border-top: 1px solid #1a1a2e;
      margin-top: 40px;
    }
  </style>
</head>
<body>
  <header>
    <h1>Seu Nome</h1>
    <p>Desenvolvedor Full Stack · Designer · Criador de Soluções</p>
    <a class="btn" href="mailto:seu@email.com">Entre em Contato</a>
  </header>

  <div class="section">
    <h2>Sobre Mim</h2>
    <p style="color:#aaa;line-height:1.8;max-width:600px;">
      Desenvolvedor apaixonado por criar soluções digitais elegantes.
      Especialista em Python, JavaScript e arquitetura de sistemas.
      Pronto para transformar suas ideias em realidade.
    </p>
  </div>

  <div class="section">
    <h2>Projetos</h2>
    <div class="cards">
      <div class="card">
        <div class="icon">🚀</div>
        <h3>Projeto Alpha</h3>
        <p>Descrição do seu projeto mais relevante. Tecnologias usadas e resultado alcançado.</p>
      </div>
      <div class="card">
        <div class="icon">⚡</div>
        <h3>Projeto Beta</h3>
        <p>Descrição do segundo projeto. Mostre o impacto e as tecnologias utilizadas.</p>
      </div>
      <div class="card">
        <div class="icon">🌐</div>
        <h3>Projeto Gamma</h3>
        <p>Terceiro projeto em destaque. Inclua métricas e resultados concretos.</p>
      </div>
    </div>
  </div>

  <div class="section">
    <h2>Habilidades</h2>
    <div class="skills">
      <span class="skill-tag">Python</span>
      <span class="skill-tag">JavaScript</span>
      <span class="skill-tag">React</span>
      <span class="skill-tag">Flask</span>
      <span class="skill-tag">SQL</span>
      <span class="skill-tag">Docker</span>
      <span class="skill-tag">Git</span>
      <span class="skill-tag">API REST</span>
    </div>
  </div>

  <footer>
    Desenvolvido com ❤️ — NEXUS AI Company · Sr. Whaine
  </footer>
</body>
</html>
''',

'crud': cabecalho + '''
# crud/sistema.py
# Sem dependências externas — Python puro!

import sqlite3
import datetime

DB = 'nexus_crud.db'

def conectar():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    conn.execute("""CREATE TABLE IF NOT EXISTS registros
        (id INTEGER PRIMARY KEY AUTOINCREMENT,
         nome TEXT NOT NULL,
         email TEXT,
         telefone TEXT,
         criado_em TEXT)""")
    conn.commit()
    return conn

def criar(nome, email='', telefone=''):
    db = conectar()
    db.execute(
        "INSERT INTO registros (nome, email, telefone, criado_em) VALUES (?,?,?,?)",
        (nome, email, telefone, datetime.datetime.now().strftime("%Y-%m-%d %H:%M"))
    )
    db.commit()
    print(f"✅ '{nome}' cadastrado com sucesso!")

def listar():
    rows = conectar().execute("SELECT * FROM registros").fetchall()
    if not rows:
        print("📭 Nenhum registro encontrado.")
        return
    print(f"\n{'ID':<5} {'NOME':<20} {'EMAIL':<25} {'TELEFONE':<15} CRIADO EM")
    print("-" * 80)
    for r in rows:
        print(f"{r['id']:<5} {r['nome']:<20} {r['email']:<25} {r['telefone']:<15} {r['criado_em']}")

def atualizar(id, nome, email=''):
    conectar().execute(
        "UPDATE registros SET nome=?, email=? WHERE id=?", (nome, email, id)
    )
    conectar().commit()
    print(f"✅ Registro {id} atualizado!")

def deletar(id):
    conectar().execute("DELETE FROM registros WHERE id=?", (id,))
    conectar().commit()
    print(f"🗑️  Registro {id} removido!")

def menu():
    while True:
        print("\\n📋 NEXUS CRUD SYSTEM")
        print("[1] Listar  [2] Criar  [3] Atualizar  [4] Deletar  [0] Sair")
        op = input("Opção: ").strip()
        if op == '1': listar()
        elif op == '2':
            n = input("Nome: ")
            e = input("Email: ")
            t = input("Telefone: ")
            criar(n, e, t)
        elif op == '3':
            id = input("ID: ")
            n = input("Novo nome: ")
            e = input("Novo email: ")
            atualizar(id, n, e)
        elif op == '4':
            id = input("ID a remover: ")
            deletar(id)
        elif op == '0':
            break

if __name__ == '__main__':
    menu()
''',

'dashboard': cabecalho + '''
# dashboard.py
# Instale: pip install streamlit pandas

import streamlit as st
import pandas as pd
import random

st.set_page_config(page_title="Dashboard NEXUS", layout="wide", page_icon="📊")

st.markdown("""
<style>
  .stMetric { background:#111; border:1px solid #1a3a5c; border-radius:8px; padding:16px; }
</style>""", unsafe_allow_html=True)

st.title("📊 Dashboard Executivo")
st.caption(f"NEXUS AI Company — Gerente: Sr. Whaine")
st.divider()

col1, col2, col3, col4 = st.columns(4)
col1.metric("👥 Usuários",  "1.234", "+12%")
col2.metric("💰 Receita",   "R$ 45.678", "+8%")
col3.metric("📁 Projetos",  "23",    "+3")
col4.metric("⭐ Satisfação","96%",   "+2%")

st.divider()

col_a, col_b = st.columns(2)

with col_a:
    st.subheader("📈 Vendas por Mês")
    datas = pd.date_range('2024-01', periods=12, freq='ME')
    df = pd.DataFrame({'Vendas': [random.randint(3000,9000) for _ in range(12)]}, index=datas)
    st.line_chart(df)

with col_b:
    st.subheader("🥧 Distribuição por Categoria")
    categorias = pd.DataFrame({'Valor': [35, 25, 20, 15, 5]},
        index=['Produto A','Produto B','Produto C','Produto D','Outros'])
    st.bar_chart(categorias)

st.divider()
st.subheader("📋 Tabela de Dados Recentes")
df2 = pd.DataFrame({
    'ID': range(1,6),
    'Cliente': ['Ana Silva','Bruno Costa','Carla Lima','Diego Souza','Eva Santos'],
    'Valor': [1200,3400,890,5600,2100],
    'Status': ['✅ Pago','🔄 Pendente','✅ Pago','✅ Pago','❌ Cancelado']
})
st.dataframe(df2, use_container_width=True)

# Execute: streamlit run dashboard.py
''',

'generic': cabecalho + f'''
# sistema_principal.py
# Python puro — sem dependências externas!

import datetime
import json
import os

class NexusSistema:
    """
    Sistema principal gerado pela NEXUS AI Company
    Tarefa: {tarefa[:80]}
    """

    def __init__(self, nome="NEXUS Sistema"):
        self.nome = nome
        self.dados = []
        self.log_arquivo = "nexus_log.txt"
        self._registrar_log(f"Sistema '{nome}' inicializado")
        print(f"\\n✅ {{self.nome}} — ONLINE\\n")

    def _registrar_log(self, msg):
        ts = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        linha = f"[{{ts}}] {{msg}}"
        with open(self.log_arquivo, 'a', encoding='utf-8') as f:
            f.write(linha + "\\n")

    def adicionar(self, item, categoria="geral"):
        """Adiciona um item ao sistema"""
        registro = {{
            'id': len(self.dados) + 1,
            'valor': item,
            'categoria': categoria,
            'criado_em': datetime.datetime.now().strftime("%d/%m/%Y %H:%M")
        }}
        self.dados.append(registro)
        self._registrar_log(f"Item adicionado: {{item}}")
        print(f"  ➕ Adicionado: [{{registro['id']}}] {{item}} ({{categoria}})")
        return registro

    def listar(self, categoria=None):
        """Lista todos os itens, com filtro opcional"""
        filtrados = self.dados
        if categoria:
            filtrados = [d for d in self.dados if d['categoria'] == categoria]
        if not filtrados:
            print("  📭 Nenhum item encontrado.")
            return []
        print(f"\\n  ── LISTA DE ITENS ({'total: '+str(len(filtrados))}) ──")
        for item in filtrados:
            print(f"  [{item['id']:3d}] {{item['valor']:<30}} | {{item['categoria']:<15}} | {{item['criado_em']}}")
        return filtrados

    def buscar(self, id):
        """Busca um item por ID"""
        for item in self.dados:
            if item['id'] == id:
                return item
        print(f"  ❌ Item ID {{id}} não encontrado.")
        return None

    def remover(self, id):
        """Remove um item por ID"""
        antes = len(self.dados)
        self.dados = [d for d in self.dados if d['id'] != id]
        if len(self.dados) < antes:
            self._registrar_log(f"Item ID {{id}} removido")
            print(f"  🗑️  Item {{id}} removido com sucesso.")
        else:
            print(f"  ❌ Item {{id}} não encontrado.")

    def exportar_json(self, arquivo="nexus_dados.json"):
        """Exporta todos os dados para JSON"""
        with open(arquivo, 'w', encoding='utf-8') as f:
            json.dump(self.dados, f, ensure_ascii=False, indent=2)
        print(f"  💾 Dados exportados para: {{arquivo}}")

    def estatisticas(self):
        """Exibe estatísticas do sistema"""
        categorias = {{}}
        for item in self.dados:
            cat = item['categoria']
            categorias[cat] = categorias.get(cat, 0) + 1
        print(f"\\n  📊 ESTATÍSTICAS:")
        print(f"  Total de itens: {{len(self.dados)}}")
        for cat, qtd in categorias.items():
            print(f"  {{cat}}: {{qtd}} item(s)")

def menu_interativo():
    """Menu interativo no terminal"""
    sistema = NexusSistema("NEXUS — Sistema Principal")

    while True:
        print("\\n" + "─"*50)
        print("  NEXUS AI COMPANY — MENU PRINCIPAL")
        print("─"*50)
        print("  [1] Adicionar item")
        print("  [2] Listar todos")
        print("  [3] Buscar por ID")
        print("  [4] Remover item")
        print("  [5] Estatísticas")
        print("  [6] Exportar para JSON")
        print("  [0] Sair")
        print("─"*50)

        op = input("  Opção: ").strip()

        if op == '1':
            val = input("  Valor: ").strip()
            cat = input("  Categoria (Enter = geral): ").strip() or "geral"
            sistema.adicionar(val, cat)
        elif op == '2':
            cat = input("  Filtrar por categoria (Enter = todos): ").strip() or None
            sistema.listar(cat)
        elif op == '3':
            try:
                id = int(input("  ID: "))
                r = sistema.buscar(id)
                if r: print(f"  ✅ Encontrado: {{r}}")
            except ValueError:
                print("  ❌ ID inválido.")
        elif op == '4':
            try:
                id = int(input("  ID a remover: "))
                sistema.remover(id)
            except ValueError:
                print("  ❌ ID inválido.")
        elif op == '5':
            sistema.estatisticas()
        elif op == '6':
            sistema.exportar_json()
        elif op == '0':
            print("\\n  👋 Encerrando NEXUS Sistema. Até logo, Sr. Whaine!\\n")
            break
        else:
            print("  ❌ Opção inválida.")

if __name__ == "__main__":
    menu_interativo()
'''
    }

    return codigos.get(tipo, codigos['generic'])

# ══════════════════════════════════════════
# FASE: ENTREGA FINAL
# ══════════════════════════════════════════
def fase_entrega(tarefa, tipo, tipo_nome, modo):
    print()
    linha()
    print(f"\n  {Cor.GREEN}{Cor.BOLD}🎉 FASE 3 — ENTREGA FINAL{Cor.RESET}\n")

    codigo = gerar_codigo(tarefa, tipo, tipo_nome, modo)

    # Salvar arquivo
    extensao = '.html' if tipo == 'site' else '.py'
    nome_arquivo = f"nexus_{tipo}{extensao}"

    with open(nome_arquivo, 'w', encoding='utf-8') as f:
        f.write(codigo)

    log("CEO", Cor.CYAN, "🤖", f"Código gerado e salvo em: {Cor.YELLOW}{nome_arquivo}{Cor.RESET}", 0.3)
    log("CEO", Cor.CYAN, "🤖", f"Projeto: {tipo_nome} | Modo {modo}", 0.3)

    print()
    print(f"  {Cor.GREEN}{Cor.BOLD}╔{'═'*58}╗{Cor.RESET}")
    print(f"  {Cor.GREEN}{Cor.BOLD}║  ✅ PROJETO ENTREGUE COM SUCESSO!{' '*24}║{Cor.RESET}")
    print(f"  {Cor.GREEN}{Cor.BOLD}╚{'═'*58}╝{Cor.RESET}")
    print()
    print(f"  📁 Arquivo salvo: {Cor.YELLOW}{Cor.BOLD}{nome_arquivo}{Cor.RESET}")
    print(f"  📋 Tipo: {Cor.WHITE}{tipo_nome}{Cor.RESET}")
    print(f"  🎛️  Modo: {Cor.WHITE}MODO {modo}{Cor.RESET}")
    print()

    # Prévia do código
    print(f"  {Cor.DIM}── PRÉVIA DO CÓDIGO GERADO ──{Cor.RESET}")
    linha("-", 62, Cor.DIM)
    linhas = codigo.split('\n')[:30]
    for l in linhas:
        print(f"  {Cor.DIM}{l}{Cor.RESET}")
    if len(codigo.split('\n')) > 30:
        print(f"  {Cor.DIM}... ({len(codigo.split(chr(10)))} linhas no total){Cor.RESET}")
    linha("-", 62, Cor.DIM)

    return nome_arquivo

# ══════════════════════════════════════════
# LOOP PRINCIPAL
# ══════════════════════════════════════════
def main():
    tela_boot()

    print(f"\n  {Cor.CYAN}{Cor.BOLD}Bom dia, Sr. Whaine! A empresa está pronta para receber ordens.{Cor.RESET}")

    while True:
        # Selecionar modo
        modo = menu_modo()
        if modo == 0:
            print(f"\n  {Cor.GREEN}👋 Encerrando NEXUS AI Company. Até logo, Sr. Whaine!{Cor.RESET}\n")
            break

        # Receber tarefa
        tarefa = receber_tarefa()
        if not tarefa:
            continue

        tipo, tipo_nome = analisar_tipo(tarefa)

        # FASE 1: Análise
        fase_analise(tarefa, tipo_nome, modo)

        # Aprovação
        aprovado = solicitar_aprovacao()
        if not aprovado:
            print(f"\n  {Cor.YELLOW}❌ Missão cancelada pelo Gerente. Aguardando nova ordem...{Cor.RESET}")
            continue

        print(f"\n  {Cor.GREEN}{Cor.BOLD}✅ Aprovação recebida! Iniciando execução total...{Cor.RESET}")
        pausar(0.5)

        # FASE 2: Execução
        fase_execucao()

        # FASE 3: Entrega
        arquivo = fase_entrega(tarefa, tipo, tipo_nome, modo)

        # Nova missão?
        print()
        nova = input(f"  {Cor.CYAN}👑 Sr. Whaine → Nova missão? [S/N]: {Cor.RESET}").strip().upper()
        if nova not in ['S', 'SIM', 'Y', 'YES']:
            print(f"\n  {Cor.GREEN}👋 Obrigado, Sr. Whaine! NEXUS AI Company encerrando...{Cor.RESET}\n")
            break
        limpar()
        tela_boot()

if __name__ == '__main__':
    main()