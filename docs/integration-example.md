# Exemplo de Integração entre Backend e Modelo de IA

## Cenário
Um usuário acessa o dashboard e solicita análise completa do FII HGLG11. O backend precisa integrar com o serviço de IA para obter predições e recomendações.

## Fluxo de Integração

### 1. Chamada da API do Backend
```typescript
// Controller (NestJS)
@Controller('analise')
export class AnaliseController {
  constructor(private readonly analiseService: AnaliseService) {}

  @Get(':codigo')
  async getAnalise(@Param('codigo') codigo: string) {
    return this.analiseService.getAnaliseCompleta(codigo);
  }
}
```

### 2. Serviço de Análise (Backend)
```typescript
// Service (NestJS)
@Injectable()
export class AnaliseService {
  constructor(
    private readonly fiiService: FiiService,
    private readonly aiService: AiService,
    private readonly cacheManager: Cache,
  ) {}

  async getAnaliseCompleta(codigo: string): Promise<AnaliseCompleta> {
    // Check cache first
    const cacheKey = `analise:${codigo}`;
    const cached = await this.cacheManager.get(cacheKey);

    if (cached) {
      return cached as AnaliseCompleta;
    }

    // Get FII data from database
    const fiiData = await this.fiiService.getFiiByCodigo(codigo);

    if (!fiiData) {
      throw new NotFoundException(`FII ${codigo} não encontrado`);
    }

    // Call AI service for analysis
    const aiAnalysis = await this.aiService.analyzeFii(codigo, fiiData);

    // Combine data
    const analiseCompleta: AnaliseCompleta = {
      fii: fiiData,
      ai: aiAnalysis,
      timestamp: new Date(),
    };

    // Cache for 15 minutes
    await this.cacheManager.set(cacheKey, analiseCompleta, 900);

    return analiseCompleta;
  }
}
```

### 3. Serviço de IA (Backend)
```typescript
// AI Service (NestJS)
@Injectable()
export class AiService {
  constructor(private readonly httpService: HttpService) {}

  async analyzeFii(codigo: string, fiiData: any): Promise<AiAnalysis> {
    try {
      const response = await this.httpService.post(
        `${process.env.AI_API_URL}/analyze/${codigo}`,
        {
          preco_atual: fiiData.preco_atual,
          dividend_yield: fiiData.dividend_yield,
          p_vp: fiiData.p_vp,
          vacancia: fiiData.vacancia,
          volume_diario: fiiData.volume_diario,
          variacao_dia: fiiData.variacao_dia,
          variacao_mes: fiiData.variacao_mes,
          variacao_ano: fiiData.variacao_ano,
        },
        {
          timeout: 10000, // 10 second timeout
        }
      );

      return response.data;
    } catch (error) {
      // Fallback to basic analysis if AI service fails
      return this.fallbackAnalysis(fiiData);
    }
  }

  private fallbackAnalysis(fiiData: any): AiAnalysis {
    // Basic rule-based analysis as fallback
    const score = this.calculateBasicScore(fiiData);

    return {
      attractiveness: {
        score: score,
        recommendation: score > 70 ? 'comprar' : score > 40 ? 'manter' : 'evitar',
        justification: 'Análise básica (serviço de IA indisponível)',
      },
      price_prediction: null,
      additional_metrics: {
        volatility: 0.2,
        sharpe_ratio: 1.5,
        risk_level: 'medio',
      },
    };
  }

  private calculateBasicScore(fiiData: any): number {
    let score = 50;

    if (fiiData.dividend_yield > 8) score += 20;
    if (fiiData.p_vp < 1.1) score += 15;
    if (fiiData.vacancia < 10) score += 15;

    return Math.max(0, Math.min(100, score));
  }
}
```

### 4. Resposta da API de IA (Python/Flask)
```python
# ML API Response
{
  "codigo": "HGLG11",
  "attractiveness": {
    "score": 85.5,
    "recommendation": "comprar",
    "justification": "Dividend yield atrativo de 8.2%; P/VP favorável de 1.05; Baixa vacância física de 2.1%"
  },
  "price_prediction": {
    "predicted_price": 192.30,
    "confidence_lower": 183.70,
    "confidence_upper": 200.90,
    "prediction_date": "2024-02-15",
    "days_ahead": 30
  },
  "additional_metrics": {
    "volatility": 0.15,
    "sharpe_ratio": 1.8,
    "risk_level": "baixo"
  },
  "analysis_timestamp": "2024-01-16T10:30:00Z"
}
```

### 5. Resposta Final da API (Backend)
```json
{
  "fii": {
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
    }
  },
  "ai": {
    "attractiveness": {
      "score": 85.5,
      "recommendation": "comprar",
      "justification": "Dividend yield atrativo de 8.2%; P/VP favorável de 1.05; Baixa vacância física de 2.1%"
    },
    "price_prediction": {
      "predicted_price": 192.30,
      "confidence_lower": 183.70,
      "confidence_upper": 200.90,
      "prediction_date": "2024-02-15",
      "days_ahead": 30
    },
    "additional_metrics": {
      "volatility": 0.15,
      "sharpe_ratio": 1.8,
      "risk_level": "baixo"
    }
  },
  "timestamp": "2024-01-16T10:30:00.000Z"
}
```

## Tratamento de Erros e Resilience

### Circuit Breaker Pattern
```typescript
// AI Service with Circuit Breaker
@Injectable()
export class AiService {
  private circuitBreaker = {
    failures: 0,
    lastFailureTime: 0,
    state: 'closed', // closed, open, half-open
  };

  async analyzeFii(codigo: string, fiiData: any): Promise<AiAnalysis> {
    if (this.circuitBreaker.state === 'open') {
      if (Date.now() - this.circuitBreaker.lastFailureTime > 60000) {
        this.circuitBreaker.state = 'half-open';
      } else {
        return this.fallbackAnalysis(fiiData);
      }
    }

    try {
      const result = await this.callAiService(codigo, fiiData);
      this.resetCircuitBreaker();
      return result;
    } catch (error) {
      this.recordFailure();
      return this.fallbackAnalysis(fiiData);
    }
  }

  private recordFailure() {
    this.circuitBreaker.failures++;
    this.circuitBreaker.lastFailureTime = Date.now();

    if (this.circuitBreaker.failures >= 5) {
      this.circuitBreaker.state = 'open';
    }
  }

  private resetCircuitBreaker() {
    this.circuitBreaker.failures = 0;
    this.circuitBreaker.state = 'closed';
  }
}
```

### Retry Logic
```typescript
// HTTP Service with Retry
@Injectable()
export class HttpService {
  async postWithRetry(url: string, data: any, options: any = {}): Promise<any> {
    const maxRetries = 3;
    let lastError;

    for (let attempt = 1; attempt <= maxRetries; attempt++) {
      try {
        return await this.httpService.post(url, data, {
          ...options,
          timeout: 5000 * attempt, // Exponential backoff
        });
      } catch (error) {
        lastError = error;

        if (attempt < maxRetries) {
          await new Promise(resolve => setTimeout(resolve, 1000 * attempt));
        }
      }
    }

    throw lastError;
  }
}
```

## Monitoramento da Integração

### Métricas Coletadas
```typescript
// Monitoring Service
@Injectable()
export class MonitoringService {
  async recordAiCall(codigo: string, success: boolean, duration: number) {
    // Record metrics
    this.metrics.increment('ai_calls_total', { success: success.toString() });
    this.metrics.histogram('ai_call_duration', duration, { endpoint: 'analyze' });

    if (!success) {
      this.metrics.increment('ai_call_failures', { codigo });
    }
  }

  async recordFallbackUsage(codigo: string) {
    this.metrics.increment('ai_fallback_usage', { codigo });
  }
}
```

### Health Check da API de IA
```typescript
// Health Check Service
@Injectable()
export class HealthCheckService {
  @Cron('*/5 * * * *') // Every 5 minutes
  async checkAiServiceHealth() {
    try {
      const response = await this.httpService.get(`${process.env.AI_API_URL}/health`);
      const isHealthy = response.data.status === 'healthy';

      this.metrics.gauge('ai_service_health', isHealthy ? 1 : 0);

      if (!isHealthy) {
        // Send alert
        await this.alertService.sendAlert('AI service is unhealthy');
      }
    } catch (error) {
      this.metrics.gauge('ai_service_health', 0);
      await this.alertService.sendAlert('AI service is unreachable');
    }
  }
}
```

## Testes de Integração

### Teste Unitário
```typescript
describe('AiService', () => {
  let service: AiService;
  let httpService: HttpService;

  beforeEach(async () => {
    const module = await Test.createTestingModule({
      providers: [AiService, HttpService],
    }).compile();

    service = module.get<AiService>(AiService);
    httpService = module.get<HttpService>(HttpService);
  });

  it('should return AI analysis when service is available', async () => {
    const mockResponse = { attractiveness: { score: 85 } };
    jest.spyOn(httpService, 'post').mockResolvedValue(mockResponse);

    const result = await service.analyzeFii('HGLG11', {});

    expect(result).toEqual(mockResponse);
  });

  it('should return fallback analysis when service fails', async () => {
    jest.spyOn(httpService, 'post').mockRejectedValue(new Error('Service unavailable'));

    const result = await service.analyzeFii('HGLG11', { dividend_yield: 8 });

    expect(result.attractiveness.recommendation).toBeDefined();
    expect(result.attractiveness.score).toBeGreaterThanOrEqual(0);
  });
});
```

### Teste de Integração Completo
```typescript
describe('Analise E2E', () => {
  it('should return complete analysis for valid FII', async () => {
    const response = await request(app.getHttpServer())
      .get('/analise/HGLG11')
      .expect(200);

    expect(response.body).toHaveProperty('fii');
    expect(response.body).toHaveProperty('ai');
    expect(response.body.ai).toHaveProperty('attractiveness');
    expect(response.body.ai.attractiveness).toHaveProperty('score');
  });

  it('should return 404 for invalid FII', async () => {
    await request(app.getHttpServer())
      .get('/analise/INVALID')
      .expect(404);
  });
});
```

Este exemplo demonstra uma integração robusta entre backend e IA, com tratamento de erros, cache, circuit breaker e monitoramento completo.
