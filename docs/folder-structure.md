# Estrutura de Pastas do Projeto

```
fiisense/
├── backend/                          # API Backend (NestJS)
│   ├── src/
│   │   ├── modules/                  # Módulos da aplicação
│   │   │   ├── auth/                 # Autenticação JWT
│   │   │   ├── users/                # Gestão de usuários
│   │   │   ├── fiis/                 # Dados e análise de FIIs
│   │   │   ├── alerts/               # Sistema de alertas
│   │   │   ├── subscriptions/        # Gestão de assinaturas
│   │   │   └── ai/                   # Integração com IA
│   │   ├── common/                   # Utilitários compartilhados
│   │   │   ├── decorators/           # Decorators customizados
│   │   │   ├── guards/               # Guards de autenticação
│   │   │   ├── interceptors/         # Interceptors de resposta
│   │   │   └── filters/              # Filtros de exception
│   │   ├── config/                   # Configurações da aplicação
│   │   └── main.ts                   # Ponto de entrada
│   ├── test/                         # Testes
│   ├── package.json
│   ├── tsconfig.json
│   └── Dockerfile
│
├── frontend/                         # Dashboard (Next.js)
│   ├── components/                   # Componentes React
│   │   ├── ui/                       # Componentes base (Button, Input, etc.)
│   │   ├── charts/                   # Gráficos e visualizações
│   │   ├── forms/                    # Formulários
│   │   └── layout/                   # Layout e navegação
│   ├── pages/                        # Páginas Next.js
│   │   ├── api/                      # API routes (se necessário)
│   │   ├── dashboard/                # Dashboard principal
│   │   ├── fiis/                     # Páginas de FIIs
│   │   ├── alerts/                   # Gestão de alertas
│   │   └── profile/                  # Perfil do usuário
│   ├── hooks/                        # Custom hooks React
│   ├── lib/                          # Utilitários e configurações
│   ├── styles/                       # Estilos globais
│   ├── public/                       # Assets estáticos
│   ├── package.json
│   ├── next.config.js
│   └── tailwind.config.js
│
├── ml/                               # Modelos de IA (Python)
│   ├── models/                       # Modelos treinados
│   ├── scripts/                      # Scripts de treinamento
│   │   ├── data_collection.py        # Coleta de dados históricos
│   │   ├── preprocessing.py          # Limpeza e preparação
│   │   ├── train_model.py            # Treinamento do modelo
│   │   └── predict.py                # Script de predição
│   ├── api/                          # API Flask para predições
│   │   ├── app.py                    # Aplicação Flask
│   │   ├── routes.py                 # Rotas da API
│   │   └── utils.py                  # Utilitários
│   ├── requirements.txt
│   ├── Dockerfile
│   └── README.md
│
├── database/                         # Scripts de banco de dados
│   ├── migrations/                   # Migrações PostgreSQL
│   ├── seeds/                        # Dados iniciais
│   ├── schemas/                      # Esquemas das tabelas
│   └── docker-compose.yml            # Configuração local
│
├── alerts/                           # Serviço de notificações
│   ├── src/
│   │   ├── email/                    # Envio de e-mails
│   │   ├── telegram/                 # Bot Telegram
│   │   └── rules/                    # Regras de disparo
│   ├── config/                       # Configurações
│   ├── package.json
│   └── Dockerfile
│
├── subscriptions/                    # Gestão de assinaturas
│   ├── src/
│   │   ├── stripe/                   # Integração Stripe
│   │   ├── plans/                    # Definição de planos
│   │   └── webhooks/                 # Webhooks Stripe
│   ├── config/
│   ├── package.json
│   └── Dockerfile
│
├── docs/                             # Documentação
│   ├── api/                          # Documentação da API
│   ├── architecture.md               # Arquitetura do sistema
│   ├── tech-stack.md                 # Stack tecnológico
│   ├── deployment.md                 # Guia de deploy
│   └── user-guide.md                 # Guia do usuário
│
├── docker-compose.yml                # Orquestração geral
├── .env.example                      # Variáveis de ambiente
├── .gitignore
└── README.md
```

## Explicação dos Diretórios Principais

### backend/
Contém toda a lógica da API RESTful. Organizada em módulos independentes seguindo princípios de Domain-Driven Design (DDD). Cada módulo tem suas próprias responsabilidades e pode ser escalado independentemente.

### frontend/
Interface do usuário construída com Next.js. Estrutura componentizada para reutilização e manutenção. Páginas organizadas por funcionalidade.

### ml/
Modelos de machine learning e scripts de processamento. A API Flask permite integração com o backend principal. Modelos são versionados e podem ser retreinados periodicamente.

### database/
Scripts SQL para criação de tabelas, migrações e dados iniciais. Facilita setup local e deploy em produção.

### alerts/
Serviço independente para notificações. Permite escalabilidade separada e evita acoplamento com o backend principal.

### subscriptions/
Gestão de pagamentos e assinaturas via Stripe. Webhooks garantem sincronização em tempo real entre Stripe e nosso sistema.

### docs/
Documentação completa do projeto, incluindo arquitetura, APIs e guias de uso.
