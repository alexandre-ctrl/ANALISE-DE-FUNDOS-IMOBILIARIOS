# Modelo de Machine Learning

## Visão Geral
O sistema de IA do FiiSense utiliza uma combinação de algoritmos de machine learning para análise preditiva de Fundos Imobiliários. O modelo principal é um ensemble que combina regressão para predição de preços e classificação para avaliação de atratividade.

## Estrutura do Modelo

### 1. Features de Entrada
```python
features = [
    'preco_atual',           # Preço atual do FII
    'dividend_yield',        # Dividend Yield anual
    'p_vp',                  # Preço/Valor Patrimonial
    'vacancia',              # Vacância física (%)
    'volume_diario',         # Volume médio diário
    'variacao_dia',          # Variação do dia (%)
    'variacao_mes',          # Variação do mês (%)
    'variacao_ano',          # Variação do ano (%)
    'tipo_fii',              # Codificação do tipo (tijolo, papel, híbrido)
    'setor',                 # Setor de atuação
    'liquidez',              # Índice de liquidez
]
```

### 2. Modelo de Predição de Preços
**Algoritmo**: Random Forest Regressor + LSTM para séries temporais

**Objetivo**: Prever preço futuro em diferentes horizontes (30, 90, 180 dias)

```python
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import TimeSeriesSplit

class PricePredictor:
    def __init__(self):
        self.model = RandomForestRegressor(
            n_estimators=100,
            max_depth=10,
            random_state=42
        )
        self.scaler = StandardScaler()

    def train(self, X_train, y_train):
        X_scaled = self.scaler.fit_transform(X_train)
        self.model.fit(X_scaled, y_train)

    def predict(self, X, days_ahead=30):
        X_scaled = self.scaler.transform(X)
        prediction = self.model.predict(X_scaled)

        # Add time-based adjustment
        time_factor = self._calculate_time_factor(days_ahead)
        adjusted_prediction = prediction * time_factor

        return adjusted_prediction

    def _calculate_time_factor(self, days_ahead):
        # Longer horizons have higher uncertainty
        uncertainty = min(0.1, days_ahead / 365 * 0.05)
        return 1 + np.random.normal(0, uncertainty)
```

### 3. Modelo de Atratividade
**Algoritmo**: Gradient Boosting Classifier + Regressor Ensemble

**Objetivo**: Classificar atratividade em escala 0-100

```python
from sklearn.ensemble import GradientBoostingRegressor
from sklearn.model_selection import cross_val_score

class AttractivenessScorer:
    def __init__(self):
        self.model = GradientBoostingRegressor(
            n_estimators=200,
            learning_rate=0.1,
            max_depth=6,
            random_state=42
        )

    def train(self, X_train, y_train):
        # Cross-validation for hyperparameter tuning
        scores = cross_val_score(self.model, X_train, y_train, cv=5)
        print(f"Cross-validation R²: {scores.mean():.3f} (+/- {scores.std() * 2:.3f})")

        self.model.fit(X_train, y_train)

    def score(self, X):
        raw_score = self.model.predict(X)

        # Apply business rules adjustments
        adjusted_score = self._apply_business_rules(raw_score, X)

        # Ensure bounds
        return np.clip(adjusted_score, 0, 100)

    def _apply_business_rules(self, score, features):
        """Apply domain-specific business rules"""
        adjusted = score.copy()

        # Penalize high vacancy
        vacancy_penalty = np.where(features['vacancia'] > 15, -10, 0)
        adjusted += vacancy_penalty

        # Bonus for high dividend yield
        dy_bonus = np.where(features['dividend_yield'] > 10, 5, 0)
        adjusted += dy_bonus

        # Penalize overvalued assets
        overvalue_penalty = np.where(features['p_vp'] > 1.3, -5, 0)
        adjusted += overvalue_penalty

        return adjusted
```

## Pipeline de Treinamento

### 1. Coleta de Dados
```python
def collect_training_data():
    """Collect historical FII data for training"""
    # Connect to database
    conn = psycopg2.connect(database_config)

    # Query historical data
    query = """
    SELECT fii_codigo, data, preco_fechamento, volume,
           dividend_yield, p_vp, vacancia
    FROM fii_historico
    WHERE data >= '2020-01-01'
    ORDER BY fii_codigo, data
    """

    df = pd.read_sql(query, conn)

    # Feature engineering
    df = add_technical_indicators(df)
    df = add_market_indicators(df)

    return df
```

### 2. Pré-processamento
```python
def preprocess_data(df):
    """Clean and prepare data for training"""
    # Handle missing values
    df = df.fillna(method='ffill').fillna(method='bfill')

    # Remove outliers
    df = remove_outliers(df, columns=['preco_fechamento', 'volume'])

    # Create target variables
    df['target_price_30d'] = df.groupby('fii_codigo')['preco_fechamento'].shift(-30)
    df['target_price_90d'] = df.groupby('fii_codigo')['preco_fechamento'].shift(-90)

    # Create attractiveness score (historical performance + fundamentals)
    df['attractiveness_score'] = calculate_historical_attractiveness(df)

    # Split features and targets
    feature_cols = [col for col in df.columns if not col.startswith('target_')]
    X = df[feature_cols]
    y_price = df['target_price_30d']
    y_attractiveness = df['attractiveness_score']

    return X, y_price, y_attractiveness
```

### 3. Treinamento e Validação
```python
def train_models(X, y_price, y_attractiveness):
    """Train and validate models"""
    # Split data
    X_train, X_test, y_price_train, y_price_test = train_test_split(
        X, y_price, test_size=0.2, random_state=42
    )

    # Train price predictor
    price_model = PricePredictor()
    price_model.train(X_train, y_price_train)

    # Evaluate price model
    price_predictions = price_model.predict(X_test)
    price_mae = mean_absolute_error(y_price_test, price_predictions)
    price_r2 = r2_score(y_price_test, price_predictions)

    print(f"Price Model - MAE: {price_mae:.2f}, R²: {price_r2:.3f}")

    # Train attractiveness model
    attractiveness_model = AttractivenessScorer()
    attractiveness_model.train(X_train, y_attractiveness)

    # Evaluate attractiveness model
    attractiveness_predictions = attractiveness_model.score(X_test)
    attractiveness_mae = mean_absolute_error(y_attractiveness, attractiveness_predictions)
    attractiveness_r2 = r2_score(y_attractiveness, attractiveness_predictions)

    print(f"Attractiveness Model - MAE: {attractiveness_mae:.2f}, R²: {attractiveness_r2:.3f}")

    return price_model, attractiveness_model
```

## Integração com Backend

### API de Predição
```python
# Flask API endpoint
@app.route('/predict/<codigo>', methods=['POST'])
def predict_fii(codigo):
    data = request.get_json()

    # Load model
    model = joblib.load('models/price_prediction_model.pkl')

    # Prepare features
    features = prepare_features(data)

    # Make prediction
    prediction = model.predict(features)[0]

    return jsonify({
        'codigo': codigo,
        'predicted_price': round(prediction, 2),
        'confidence_interval': calculate_confidence_interval(prediction),
        'timestamp': datetime.now().isoformat()
    })
```

### Chamada do Backend
```typescript
// NestJS service
@Injectable()
export class AiService {
  async getFiiAnalysis(codigo: string, data: any): Promise<AiAnalysis> {
    const response = await this.httpService.post(
      `${process.env.AI_API_URL}/analyze/${codigo}`,
      data
    );

    return response.data;
  }
}
```

## Monitoramento e Re-treinamento

### Métricas de Performance
- **Accuracy**: Comparação predições vs. valores reais
- **Precision/Recall**: Para classificações de recomendação
- **MAE/RMSE**: Para predições numéricas
- **Drift Detection**: Monitoramento de mudanças na distribuição dos dados

### Re-treinamento Automático
```python
def schedule_retraining():
    """Schedule periodic model retraining"""
    schedule.every(7).days.do(retrain_models)
    schedule.every(1).month.do(update_feature_importance)

    while True:
        schedule.run_pending()
        time.sleep(3600)  # Check every hour

def retrain_models():
    """Retrain models with new data"""
    logger.info("Starting model retraining...")

    # Collect new data
    new_data = collect_training_data()

    # Retrain models
    price_model, attractiveness_model = train_models(*preprocess_data(new_data))

    # Validate new models
    if validate_models(price_model, attractiveness_model):
        # Deploy new models
        deploy_models(price_model, attractiveness_model)
        logger.info("Models retrained and deployed successfully")
    else:
        logger.error("Model validation failed, keeping old models")
```

## Limitações e Melhorias Futuras

### Limitações Atuais
- Dados limitados a fontes públicas
- Horizonte de predição limitado a 6 meses
- Não considera eventos macroeconômicos externos
- Modelos não personalizados por perfil de investidor

### Melhorias Planejadas
- Incorporação de dados alternativos (notícias, redes sociais)
- Modelos de deep learning para séries temporais
- Personalização baseada em histórico do usuário
- Ensemble de múltiplos modelos
- Explainability com SHAP values
