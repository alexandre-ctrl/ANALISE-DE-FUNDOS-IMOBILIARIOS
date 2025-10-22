# FiiSense: SaaS Inteligente de Fundos Imobiliários

## Visão Geral
FiiSense é um SaaS completo para análise, predição e recomendação de Fundos Imobiliários (FIIs) em tempo real. Utiliza IA para previsões de rentabilidade, alertas automáticos e personalização baseada no perfil do investidor.

## Funcionalidades Principais
- Coleta de dados em tempo real de APIs públicas (StatusInvest, FundsExplorer, B3)
- Análise preditiva com Machine Learning
- Dashboard responsivo com gráficos e indicadores
- Sistema de alertas via e-mail e Telegram
- Assinaturas com limites (Free, Pro, Premium)
- Segurança avançada e escalabilidade

## Stack Tecnológico
- **Backend**: Node.js + NestJS
- **Frontend**: Next.js + TailwindCSS
- **Banco de Dados**: PostgreSQL + Redis
- **IA/ML**: Python + scikit-learn + TensorFlow
- **Deploy**: Docker + Vercel (frontend) + Render (backend)
- **Monitoramento**: Grafana + Prometheus

## Estrutura do Projeto
```
fiisense/
├── backend/          # API NestJS
├── frontend/         # Dashboard Next.js
├── ml/               # Modelos de IA Python
├── database/         # Scripts SQL e migrações
├── alerts/           # Serviço de notificações
├── subscriptions/    # Gestão de assinaturas Stripe
└── docs/             # Documentação
```

## Instalação e Execução
1. Clone o repositório
2. Configure variáveis de ambiente
3. Execute `docker-compose up` para subir todos os serviços
4. Acesse o frontend em http://localhost:3000

## Contribuição
Siga as diretrizes de contribuição no arquivo CONTRIBUTING.md
