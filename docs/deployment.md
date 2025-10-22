# Plano de Deploy e Manutenção

## Estratégia de Deploy

### Infraestrutura como Código
```yaml
# docker-compose.yml (Desenvolvimento)
version: '3.8'
services:
  postgres:
    image: postgres:15
    environment:
      POSTGRES_DB: fiisense
      POSTGRES_USER: postgres
      POSTGRES_PASSWORD: password
    volumes:
      - postgres_data:/var/lib/postgresql/data
    ports:
      - "5432:5432"

  redis:
    image: redis:7-alpine
    ports:
      - "6379:6379"

  backend:
    build: ./backend
    environment:
      NODE_ENV: development
      DB_HOST: postgres
      REDIS_HOST: redis
    ports:
      - "3001:3001"
    depends_on:
      - postgres
      - redis

  frontend:
    build: ./frontend
    ports:
      - "3000:3000"

  ml-api:
    build: ./ml
    ports:
      - "5000:5000"

volumes:
  postgres_data:
```

### CI/CD Pipeline

#### GitHub Actions Workflow
```yaml
# .github/workflows/deploy.yml
name: Deploy to Production

on:
  push:
    branches: [ main ]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: Setup Node.js
        uses: actions/setup-node@v3
        with:
          node-version: '18'
      - name: Install dependencies
        run: npm ci
        working-directory: backend
      - name: Run tests
        run: npm test
        working-directory: backend

  build-and-deploy:
    needs: test
    runs-on: ubuntu-latest
    steps:
      - name: Deploy Backend to Render
        run: |
          curl -X POST ${{ secrets.RENDER_DEPLOY_HOOK }}

      - name: Deploy Frontend to Vercel
        run: |
          npx vercel --prod --token ${{ secrets.VERCEL_TOKEN }}
```

## Estratégia de Deploy por Ambiente

### Desenvolvimento
- **Local**: Docker Compose
- **Branch**: `develop`
- **Deploy**: Manual via script
- **Banco**: PostgreSQL local com dados de teste

### Staging
- **Plataforma**: Render (backend) + Vercel (frontend)
- **Branch**: `staging`
- **Deploy**: Automático via GitHub Actions
- **Banco**: PostgreSQL na nuvem (instância pequena)
- **Acesso**: Restrito à equipe

### Produção
- **Plataforma**: Render (backend) + Vercel (frontend)
- **Branch**: `main`
- **Deploy**: Automático via GitHub Actions
- **Banco**: PostgreSQL managed (com réplicas)
- **CDN**: Cloudflare para assets estáticos

## Configuração de Produção

### Variáveis de Ambiente
```bash
# Backend (.env.production)
NODE_ENV=production
PORT=3001
DB_HOST=your-postgres-host
DB_PORT=5432
DB_NAME=fiisense_prod
DB_USERNAME=fiisense_user
DB_PASSWORD=your-secure-password
REDIS_URL=redis://your-redis-host:6379
JWT_SECRET=your-jwt-secret
AI_API_URL=https://your-ml-api.com
STRIPE_SECRET_KEY=sk_live_...
STRIPE_WEBHOOK_SECRET=whsec_...
FRONTEND_URL=https://fiisense.com
EMAIL_API_KEY=your-sendgrid-key
TELEGRAM_BOT_TOKEN=your-bot-token
```

### Segurança em Produção
```typescript
// Helmet configuration for production
app.use(helmet({
  contentSecurityPolicy: {
    directives: {
      defaultSrc: ["'self'"],
      styleSrc: ["'self'", "'unsafe-inline'", "fonts.googleapis.com"],
      fontSrc: ["'self'", "fonts.gstatic.com"],
      imgSrc: ["'self'", "data:", "https:"],
      scriptSrc: ["'self'"],
      connectSrc: ["'self'", "https://api.stripe.com"],
    },
  },
  hsts: {
    maxAge: 31536000,
    includeSubDomains: true,
    preload: true
  }
}));
```

## Escalabilidade

### Horizontal Scaling
```typescript
// Cluster configuration (PM2)
module.exports = {
  apps: [{
    name: 'fiisense-backend',
    script: 'dist/main.js',
    instances: 'max', // CPU cores
    exec_mode: 'cluster',
    env: {
      NODE_ENV: 'production',
      PORT: 3001
    },
    env_production: {
      NODE_ENV: 'production',
      PORT: 3001
    }
  }]
};
```

### Load Balancing
```
Internet
    │
    ▼
[Cloudflare] (CDN + WAF)
    │
    ▼
[Load Balancer] (AWS ALB / Nginx)
    │
    ├─► [Backend Instance 1]
    ├─► [Backend Instance 2]
    └─► [Backend Instance 3]
        │
        ├─► [PostgreSQL Primary]
        │   └─► [PostgreSQL Replica]
        │
        └─► [Redis Cluster]
```

### Database Scaling
```sql
-- Read replicas configuration
-- Primary: Write operations
-- Replicas: Read operations

-- Connection routing in application
const getConnection = (operation: 'read' | 'write') => {
  if (operation === 'write') {
    return primaryConnection;
  }

  // Round-robin between replicas
  const replicaIndex = Math.floor(Math.random() * replicas.length);
  return replicas[replicaIndex];
};
```

## Monitoramento

### Métricas Coletadas
```typescript
// Prometheus metrics
import { collectDefaultMetrics, register } from 'prom-client';

collectDefaultMetrics();

// Custom metrics
const httpRequestDuration = new Histogram({
  name: 'http_request_duration_seconds',
  help: 'Duration of HTTP requests in seconds',
  labelNames: ['method', 'route', 'status_code'],
});

const aiRequestCount = new Counter({
  name: 'ai_requests_total',
  help: 'Total number of AI API requests',
  labelNames: ['endpoint', 'status'],
});
```

### Dashboard Grafana
```
Painéis de Monitoramento:
├── Performance da API
│   ├── Latência por endpoint
│   ├── Taxa de erro por serviço
│   └── Throughput
├── Banco de Dados
│   ├── Conexões ativas
│   ├── Query performance
│   └── Cache hit rate
├── IA/ML
│   ├── Tempo de resposta da API
│   ├── Accuracy dos modelos
│   └── Uso de fallback
└── Negócios
    ├── Usuários ativos
    ├── Conversões de assinatura
    └── Alertas disparados
```

### Alertas
```yaml
# Prometheus Alert Rules
groups:
  - name: fiisense_alerts
    rules:
      - alert: HighErrorRate
        expr: rate(http_requests_total{status=~"5.."}[5m]) / rate(http_requests_total[5m]) > 0.05
        for: 5m
        labels:
          severity: critical
        annotations:
          summary: "High error rate detected"

      - alert: AIServiceDown
        expr: up{job="ai-service"} == 0
        for: 2m
        labels:
          severity: warning
        annotations:
          summary: "AI service is down"

      - alert: DatabaseHighConnections
        expr: pg_stat_activity_count > 80
        for: 5m
        labels:
          severity: warning
        annotations:
          summary: "Database connection pool near capacity"
```

## Backup e Recuperação

### Estratégia de Backup
```bash
# Database backup script
#!/bin/bash
DATE=$(date +%Y%m%d_%H%M%S)
BACKUP_DIR="/backups"
DB_NAME="fiisense_prod"

# Create backup
pg_dump -h $DB_HOST -U $DB_USER -d $DB_NAME > $BACKUP_DIR/fiisense_$DATE.sql

# Compress
gzip $BACKUP_DIR/fiisense_$DATE.sql

# Upload to cloud storage
aws s3 cp $BACKUP_DIR/fiisense_$DATE.sql.gz s3://fiisense-backups/

# Clean old backups (keep last 30 days)
find $BACKUP_DIR -name "fiisense_*.sql.gz" -mtime +30 -delete
```

### Disaster Recovery
```
RTO (Recovery Time Objective): 4 horas
RPO (Recovery Point Objective): 1 hora

Plano de Recuperação:
1. Detectar falha via monitoramento
2. Isolar instância com problema
3. Provisionar nova instância
4. Restaurar backup mais recente
5. Redirecionar tráfego
6. Validar funcionamento
```

## Manutenção

### Janelas de Manutenção
- **Deploy de rotina**: Terças e quintas, 02:00-04:00 BRT
- **Manutenção maior**: Primeira segunda do mês, 01:00-03:00 BRT
- **Comunicação**: E-mail para usuários 24h antes

### Atualizações de Segurança
```yaml
# Dependabot configuration
version: 2
updates:
  - package-ecosystem: "npm"
    directory: "/backend"
    schedule:
      interval: "weekly"
    open-pull-requests-limit: 10

  - package-ecosystem: "pip"
    directory: "/ml"
    schedule:
      interval: "weekly"
```

### Health Checks
```typescript
// Kubernetes readiness probe
app.get('/health/ready', (req, res) => {
  // Check database connection
  const dbHealthy = await checkDatabaseConnection();

  // Check Redis connection
  const redisHealthy = await checkRedisConnection();

  // Check external services
  const aiHealthy = await checkAIService();

  if (dbHealthy && redisHealthy && aiHealthy) {
    res.status(200).json({ status: 'ready' });
  } else {
    res.status(503).json({ status: 'not ready' });
  }
});

// Liveness probe
app.get('/health/live', (req, res) => {
  res.status(200).json({ status: 'alive', timestamp: new Date() });
});
```

## Custos Estimados

### Infraestrutura (por mês)
```
Render (Backend):
- Starter: $7/mês
- Pro: $25/mês (para produção)

Vercel (Frontend):
- Hobby: $0 (até 100GB bandwidth)
- Pro: $20/mês

PostgreSQL (Supabase/Aiven):
- Development: $25/mês
- Production: $200/mês (com réplicas)

Redis (Upstash/Redis Labs):
- Development: $10/mês
- Production: $50/mês

Stripe:
- 2.9% + $0.30 por transação

Monitoramento (Grafana Cloud):
- $50/mês

Total estimado: $300-500/mês (produção)
```

## Próximos Passos

### Fase 1: MVP (1-2 meses)
- [ ] Setup básico da infraestrutura
- [ ] Deploy inicial backend/frontend
- [ ] Integração com Stripe
- [ ] Monitoramento básico

### Fase 2: Otimização (3-4 meses)
- [ ] Implementar cache avançado
- [ ] Otimizar queries de banco
- [ ] Adicionar CDN
- [ ] Melhorar monitoramento

### Fase 3: Escala (5-6 meses)
- [ ] Load balancing
- [ ] Database replication
- [ ] Auto-scaling
- [ ] Disaster recovery completo

### Fase 4: Enterprise (7+ meses)
- [ ] Multi-region deployment
- [ ] Advanced security
- [ ] SLA guarantees
- [ ] White-label solution
