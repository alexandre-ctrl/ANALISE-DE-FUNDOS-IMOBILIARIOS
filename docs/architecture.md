# Arquitetura Geral do Sistema

## Visão Geral da Arquitetura
FiiSense segue uma arquitetura de microsserviços modular, dividida em camadas independentes para máxima escalabilidade e manutenção.

## Camadas do Sistema

### 1. Camada de Coleta de Dados
- **Responsabilidades**: Buscar dados de APIs externas e scraping autorizado
- **Tecnologias**: Python + Scrapy/Selenium
- **Frequência**: Atualização a cada 15 minutos
- **Armazenamento**: PostgreSQL para histórico, Redis para cache

### 2. Camada de Backend (API)
- **Framework**: NestJS (Node.js)
- **Responsabilidades**:
  - Autenticação e autorização (JWT)
  - Gerenciamento de usuários e assinaturas
  - Exposição de dados de FIIs
  - Integração com modelo de IA
  - Gerenciamento de alertas
- **Segurança**: Rate limiting, CORS, Helmet, validação de entrada

### 3. Camada de IA/Machine Learning
- **Linguagem**: Python
- **Bibliotecas**: scikit-learn, TensorFlow, Prophet
- **Funcionalidades**:
  - Previsão de rentabilidade futura
  - Classificação de atratividade (0-100)
  - Recomendações personalizadas
- **Integração**: API REST para comunicação com backend

### 4. Camada de Frontend
- **Framework**: Next.js (React)
- **Styling**: TailwindCSS
- **Funcionalidades**:
  - Dashboard com gráficos em tempo real
  - Interface responsiva (desktop/mobile)
  - Filtros e busca de FIIs
  - Gerenciamento de alertas e preferências

### 5. Camada de Notificações
- **Serviços**: E-mail (SendGrid) e Telegram (Bot API)
- **Regras de Disparo**:
  - Mudanças de tendência >5% em 24h
  - Novos dividendos acima da média
  - Quedas acentuadas sem motivo

### 6. Camada de Assinaturas
- **Provedor**: Stripe
- **Planos**:
  - Free: até 3 FIIs
  - Pro: até 20 FIIs
  - Premium: ilimitado + IA personalizada

## Fluxos de Dados

### Fluxo de Coleta
1. Scheduler dispara coleta a cada 15min
2. Dados são coletados de múltiplas fontes
3. Validação e limpeza dos dados
4. Armazenamento em PostgreSQL + cache Redis

### Fluxo de Análise
1. Usuário acessa dashboard
2. Frontend solicita dados via API
3. Backend consulta cache Redis ou DB
4. Se necessário, chama modelo de IA para predições
5. Dados retornados com análises em tempo real

### Fluxo de Alertas
1. Sistema monitora mudanças significativas
2. Regras de negócio avaliam se alerta deve ser disparado
3. Notificação enviada via e-mail/Telegram
4. Histórico salvo no banco

## Escalabilidade
- **Horizontal**: Containers Docker replicáveis
- **Vertical**: Otimização de queries e cache Redis
- **Distribuição**: Load balancer para múltiplas instâncias
- **Monitoramento**: Grafana + Prometheus para métricas

## Segurança
- Autenticação JWT com refresh tokens
- Encriptação de dados sensíveis
- Rate limiting por usuário/plano
- Logs de auditoria
- HTTPS obrigatório
