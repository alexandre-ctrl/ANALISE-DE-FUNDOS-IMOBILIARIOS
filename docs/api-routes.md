# Principais Rotas da API

## Autenticação
```typescript
// POST /api/auth/login
// Login de usuário
{
  "email": "user@example.com",
  "password": "password123"
}

// POST /api/auth/register
// Registro de novo usuário
{
  "email": "user@example.com",
  "password": "password123",
  "name": "João Silva"
}

// POST /api/auth/refresh
// Refresh do token JWT
{
  "refreshToken": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
}

// POST /api/auth/logout
// Logout do usuário
```

## Fundos Imobiliários
```typescript
// GET /api/fundos
// Lista todos os FIIs com paginação
// Query params: page, limit, tipo, search
// Headers: Authorization: Bearer <token>

// GET /api/fundos/:codigo
// Detalhes de um FII específico
// Exemplo: GET /api/fundos/HGLG11

// GET /api/fundos/:codigo/historico
// Histórico de preços do FII
// Query params: periodo (1d, 7d, 30d, 1y)
```

## Análise e IA
```typescript
// GET /api/analise/:codigo
// Análise completa do FII com predições
// Retorna: score de atratividade, recomendação, previsões

// POST /api/analise/personalizada
// Análise personalizada baseada no perfil do investidor
{
  "codigo": "HGLG11",
  "perfil": {
    "risco": "moderado", // conservador, moderado, agressivo
    "prazo": "longo", // curto, medio, longo
    "foco": "renda" // renda, crescimento, diversificado
  }
}
```

## Alertas
```typescript
// GET /api/alertas
// Lista alertas do usuário

// POST /api/alertas
// Criar novo alerta
{
  "codigo": "HGLG11",
  "tipo": "preco", // preco, dividendo, volume
  "condicao": "abaixo", // acima, abaixo, igual
  "valor": 100.50,
  "canais": ["email", "telegram"]
}

// PUT /api/alertas/:id
// Atualizar alerta

// DELETE /api/alertas/:id
// Remover alerta
```

## Usuário e Perfil
```typescript
// GET /api/usuario/perfil
// Dados do perfil do usuário

// PUT /api/usuario/perfil
// Atualizar perfil
{
  "name": "João Silva Atualizado",
  "preferences": {
    "tema": "dark",
    "notificacoes": true,
    "frequencia_alertas": "diaria"
  }
}

// GET /api/usuario/favoritos
// Lista de FIIs favoritos

// POST /api/usuario/favoritos
// Adicionar FII aos favoritos
{
  "codigo": "HGLG11"
}
```

## Assinaturas
```typescript
// GET /api/assinaturas/planos
// Lista planos disponíveis

// GET /api/assinaturas/status
// Status da assinatura atual

// POST /api/assinaturas/checkout
// Iniciar checkout Stripe
{
  "plano": "pro" // free, pro, premium
}

// POST /api/assinaturas/webhook
// Webhook do Stripe (chamado automaticamente)
```

## Respostas de Exemplo

### Resposta de FII
```json
{
  "codigo": "HGLG11",
  "nome": "CSHG Logística",
  "tipo": "tijolo",
  "preco_atual": 185.50,
  "variacao_dia": 2.15,
  "dividend_yield": 8.2,
  "p_vp": 1.05,
  "vacancia": 2.1,
  "volume_diario": 1250000,
  "ultimo_dividendo": {
    "valor": 1.52,
    "data_pagamento": "2024-01-15"
  },
  "analise": {
    "score_atratividade": 85,
    "recomendacao": "comprar",
    "previsao_rentabilidade": {
      "mes": 3.2,
      "ano": 12.8
    }
  }
}
```

### Resposta de Análise
```json
{
  "codigo": "HGLG11",
  "score_atratividade": 85,
  "recomendacao": "comprar",
  "justificativa": "FII com dividend yield atrativo e baixa vacância",
  "indicadores": {
    "fundamentalista": 82,
    "tecnico": 88,
    "mercado": 85
  },
  "previsoes": {
    "preco_30d": 192.30,
    "preco_90d": 198.50,
    "dividendos_12m": 15.80
  },
  "riscos": [
    "Volatilidade do setor logístico",
    "Dependência de contratos de locação"
  ]
}
```

## Códigos de Status HTTP
- 200: Sucesso
- 201: Criado
- 400: Bad Request (dados inválidos)
- 401: Unauthorized (token inválido)
- 403: Forbidden (plano não permite)
- 404: Not Found
- 429: Too Many Requests (rate limit)
- 500: Internal Server Error

## Rate Limiting
- Autenticação: 5 tentativas por minuto
- APIs gerais: 100 requisições por 15 minutos
- Dados em tempo real: 500 requisições por hora
