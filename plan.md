# Plano de Desenvolvimento - Sistema de Gestão Prisional

## Objetivo
Construir uma aplicação completa de gestão prisional com frontend em Reflex e backend em FastAPI, incluindo autenticação, dashboard com estatísticas, e CRUD completo para todas as entidades.

## Entidades do Sistema
- Usuario (usuários do sistema)
- Instituicao (estabelecimentos prisionais)
- Funcionario (funcionários)
- Recluso (presos)
- Visita (visitas aos presos)
- ProntuarioSaude (prontuários de saúde)
- AtendimentoMedico (atendimentos médicos)
- Log (registro de ações)

---

## Fase 1: Estrutura Base, Backend API e Autenticação ✅
**Objetivo**: Criar a estrutura de pastas separando frontend/backend, configurar FastAPI com SQLAlchemy 2 + MySQL, implementar autenticação e login UI

- [x] Criar estrutura de pastas: `/backend` (FastAPI) e atualizar `/app` (Reflex frontend)
- [x] Configurar backend: schemas Pydantic, models SQLAlchemy 2, database config MySQL, CRUD base
- [x] Implementar autenticação JWT no backend com endpoints de login
- [x] Criar página de Login no frontend com validação e integração com API
- [x] Criar layout base com sidebar de navegação e header

**✅ BACKEND COMPLETO IMPLEMENTADO:**
- Todos os models SQLAlchemy 2 com relacionamentos
- Todos os schemas Pydantic com validações
- Sistema de autenticação JWT completo
- Operações CRUD genéricas e específicas
- Endpoints REST para todas entidades
- Configuração MySQL com connection pool
- Mixins para timestamps e soft delete
- Sistema de logs de auditoria
- Documentação automática com Swagger

---

## Fase 2: Dashboard e Gestão de Instituições ✅
**Objetivo**: Implementar dashboard com gráficos estatísticos e CRUD completo de Instituições

- [x] Criar página Dashboard com cards de estatísticas (total de reclusos, instituições, funcionários, visitas)
- [x] Adicionar gráficos: distribuição de reclusos por instituição, níveis de segurança, regime de pena
- [x] Implementar CRUD de Instituições: lista com paginação, formulário de cadastro/edição com validação
- [x] Integrar todas operações com endpoints da API do backend

---

## Fase 3: Gestão de Funcionários e Reclusos ✅
**Objetivo**: Implementar CRUD completo para Funcionários e Reclusos com relacionamentos

- [x] Criar CRUD de Funcionários: lista com paginação e busca, formulário completo (incluindo seleção de instituição)
- [x] Criar CRUD de Reclusos: lista com paginação e filtros, formulário completo (foto, dados pessoais, regime, instituição)
- [x] Adicionar validações específicas: CPF, telefone, datas, campos obrigatórios
- [x] Implementar relacionamentos: exibir instituição vinculada em tabelas e formulários

---

## Fase 4: Gestão de Saúde (Prontuários e Atendimentos) ✅
**Objetivo**: Implementar sistema de saúde com prontuários e atendimentos médicos

- [x] Criar CRUD de Prontuários de Saúde: vinculado a cada recluso, formulário com tipo sanguíneo, alergias, medicações
- [x] Criar CRUD de Atendimentos Médicos: lista filtrada por recluso, formulário de registro de atendimento
- [x] Adicionar visualização integrada: mostrar prontuário e histórico de atendimentos na página do recluso
- [x] Implementar gráficos de saúde no dashboard: atendimentos por mês, tipos de atendimento

---

## Fase 5: Gestão de Visitas e Sistema de Logs ✅
**Objetivo**: Implementar controle de visitas e sistema de auditoria

- [x] Criar CRUD de Visitas: lista com paginação, formulário de registro (visitante, data/hora, recluso)
- [x] Adicionar filtros e buscas: por recluso, por data, por visitante
- [x] Implementar sistema de Logs: registrar todas ações CRUD automaticamente
- [x] Criar página de Logs: lista de logs com filtros por usuário, ação e data

---

## Fase 6: Backend API REST Completo ✅
**Objetivo**: API FastAPI completa com todos os endpoints

- [x] Criar estrutura do backend separada (`/backend`)
- [x] Implementar todos os models SQLAlchemy 2 com MySQL
- [x] Criar schemas Pydantic com validações
- [x] Implementar autenticação JWT (login, tokens, middleware)
- [x] Desenvolver operações CRUD para todas entidades
- [x] Criar endpoints REST completos:
  - POST /auth/login - Login JWT
  - GET /auth/me - Usuário autenticado
  - CRUD /usuarios - Gestão de usuários (admin apenas)
  - CRUD /instituicoes - Gestão de instituições
  - CRUD /funcionarios - Gestão de funcionários
  - CRUD /reclusos - Gestão de reclusos (com filtros)
  - CRUD /visitas - Gestão de visitas
  - CRUD /prontuarios - Prontuários de saúde
  - CRUD /atendimentos - Atendimentos médicos
  - GET /logs - Logs de auditoria
  - GET /stats/dashboard - Estatísticas para dashboard
  - GET /count/* - Contadores de entidades
- [x] Implementar paginação em todas listagens
- [x] Adicionar sistema de logs automático
- [x] Configurar CORS para integração com frontend
- [x] Soft delete para entidades relevantes
- [x] Documentação automática (Swagger/OpenAPI)

---

## Fase 7: Integração Frontend-Backend ✅
**Objetivo**: Conectar o frontend Reflex com a API FastAPI

- [x] Criar serviço HTTP no frontend para chamadas à API (`app/services/api_service.py`)
- [x] Criar configuração com URL da API (`app/config.py`)
- [x] Atualizar AuthState para fazer login real via API
- [x] Implementar interceptor de requisições para adicionar JWT token automaticamente
- [x] Substituir dados mock por chamadas reais em todos os states:
  - [x] DashboardState - buscar estatísticas de /stats/dashboard
  - [x] InstituicaoState - CRUD via /instituicoes
  - [x] EmployeeState - CRUD via /funcionarios
  - [x] ReclusoState - CRUD via /reclusos
  - [x] VisitaState - CRUD via /visitas
  - [x] ProntuarioState - CRUD via /prontuarios
  - [x] AtendimentoState - CRUD via /atendimentos
  - [x] UserState - CRUD via /usuarios
  - [x] LogState - buscar de /logs
- [x] Adicionar tratamento de erros HTTP (401, 403, 404, 500)
- [x] Implementar redirecionamento automático para login se não autenticado
- [x] Adicionar toasts de feedback para operações (sucesso, erro)

---

## Fase 8: Refinamentos Finais e Deploy 🔄
**Objetivo**: Melhorias finais de UX e preparação para produção

- [ ] Adicionar skeleton loaders durante carregamento de dados
- [ ] Refinar responsividade em todas as páginas
- [ ] Adicionar confirmação antes de deletar registros
- [ ] Implementar refresh de token automático
- [ ] Testes de integração completos frontend-backend
- [ ] Documentação de usuário final
- [ ] Configurar ambiente de produção
- [ ] Deploy do backend (Docker + Gunicorn)
- [ ] Deploy do frontend
- [ ] Configurar HTTPS e domínio

---

## Documentação Criada ✅

### Backend:
- `backend/README.md` - Documentação completa da API
- `backend/.env.example` - Template de configuração
- `backend/init_data.py` - Script para criar dados iniciais
- `backend/.gitignore` - Configuração Git

### Frontend:
- `app/config.py` - Configuração da URL da API
- `app/services/api_service.py` - Cliente HTTP para comunicação com API

### Projeto:
- `QUICK_START.md` - Guia rápido de instalação e uso

---

## Notas Técnicas

### Frontend (Reflex)
- Tema Modern SaaS (emerald + gray, fonte Raleway)
- Componentes reutilizáveis
- Estados com paginação e filtros
- Formulários com validação
- Gráficos com Recharts
- Cliente HTTP com httpx
- Autenticação JWT com localStorage
- Tratamento de erros HTTP

### Backend (FastAPI)
- FastAPI + SQLAlchemy 2 + MySQL
- Autenticação JWT com bcrypt
- Validações Pydantic
- Soft delete com mixins
- Timestamps automáticos
- Logs de auditoria
- Paginação e filtros
- Documentação Swagger
- CORS configurável

### Banco de Dados
- MySQL 8.0+
- Character set: utf8mb4
- Collation: utf8mb4_unicode_ci
- IDs com nanoid (40 chars)

### Integração
- API REST completa
- JWT Bearer token em todas requisições
- Tratamento de erros 401/403 com redirecionamento
- Toasts de feedback
- Paginação server-side
- Filtros e buscas

---

## Como Executar

### 1. Backend (FastAPI)
```bash
cd backend
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou venv\Scripts\activate  # Windows
pip install -r requirements.txt
cp .env.example .env
# Editar .env com suas configurações MySQL
python init_db.py  # Criar tabelas
python init_data.py  # Dados iniciais
uvicorn main:app --reload
```
Backend rodará em: http://localhost:8000
Documentação Swagger: http://localhost:8000/docs

### 2. Frontend (Reflex)
```bash
# Na raiz do projeto
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou venv\Scripts\activate  # Windows
pip install -r requirements.txt
reflex init  # Apenas na primeira vez
reflex run
```
Frontend rodará em: http://localhost:3000

### 3. Configuração
Criar arquivo `.env` na raiz do projeto frontend:
```
API_URL=http://localhost:8000/api/v1
```

### 4. Login padrão
- Email: admin@sistema.com
- Senha: admin123

---

## Status Geral

✅ **Backend API**: 100% completo
✅ **Frontend UI**: 100% completo
✅ **Integração**: 100% completo
🔄 **Refinamentos**: Em andamento
⏳ **Deploy**: Pendente

---

## Próximos Passos

1. **Refinamentos de UX (Fase 8)**
   - Skeleton loaders
   - Confirmações de deleção
   - Refresh token automático
   - Testes completos

2. **Deploy**
   - Configurar ambiente de produção
   - Deploy do backend (Docker)
   - Deploy do frontend
   - Configurar HTTPS
