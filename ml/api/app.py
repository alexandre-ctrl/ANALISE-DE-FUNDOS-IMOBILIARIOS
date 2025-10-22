from flask import Flask, request, jsonify
from flask_cors import CORS
import joblib
import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import logging
from loguru import logger

app = Flask(__name__)
CORS(app)

# Configure logging
logger.add("logs/ml_api.log", rotation="1 day", retention="7 days")

# Load models (in production, load from cloud storage)
try:
    price_model = joblib.load('models/price_prediction_model.pkl')
    attractiveness_model = joblib.load('models/attractiveness_model.pkl')
    logger.info("Models loaded successfully")
except Exception as e:
    logger.error(f"Error loading models: {e}")
    price_model = None
    attractiveness_model = None

class FiiAnalyzer:
    def __init__(self):
        self.features = [
            'preco_atual', 'dividend_yield', 'p_vp', 'vacancia',
            'volume_diario', 'variacao_dia', 'variacao_mes', 'variacao_ano'
        ]

    def preprocess_data(self, fii_data):
        """Preprocess FII data for model input"""
        df = pd.DataFrame([fii_data])

        # Handle missing values
        df = df.fillna(df.mean())

        # Normalize features
        for feature in self.features:
            if feature in df.columns:
                # Simple normalization (in production, use trained scaler)
                df[feature] = (df[feature] - df[feature].mean()) / df[feature].std()

        return df[self.features]

    def predict_price(self, fii_data, days_ahead=30):
        """Predict future price"""
        if price_model is None:
            return {"error": "Price prediction model not available"}

        try:
            processed_data = self.preprocess_data(fii_data)
            prediction = price_model.predict(processed_data)[0]

            # Add some randomness for confidence interval
            confidence_interval = prediction * 0.05  # 5% confidence interval

            future_date = datetime.now() + timedelta(days=days_ahead)

            return {
                "predicted_price": round(float(prediction), 2),
                "confidence_lower": round(float(prediction - confidence_interval), 2),
                "confidence_upper": round(float(prediction + confidence_interval), 2),
                "prediction_date": future_date.strftime("%Y-%m-%d"),
                "days_ahead": days_ahead
            }
        except Exception as e:
            logger.error(f"Error in price prediction: {e}")
            return {"error": str(e)}

    def calculate_attractiveness_score(self, fii_data, user_profile=None):
        """Calculate FII attractiveness score (0-100)"""
        if attractiveness_model is None:
            # Fallback calculation without ML model
            return self._fallback_attractiveness_score(fii_data, user_profile)

        try:
            processed_data = self.preprocess_data(fii_data)
            score = attractiveness_model.predict(processed_data)[0]

            # Ensure score is between 0 and 100
            score = max(0, min(100, score))

            return {
                "score": round(float(score), 1),
                "recommendation": self._get_recommendation(score),
                "justification": self._generate_justification(fii_data, score)
            }
        except Exception as e:
            logger.error(f"Error in attractiveness calculation: {e}")
            return self._fallback_attractiveness_score(fii_data, user_profile)

    def _fallback_attractiveness_score(self, fii_data, user_profile=None):
        """Fallback attractiveness calculation using business rules"""
        score = 50  # Base score

        # Dividend yield factor (higher is better)
        dy = fii_data.get('dividend_yield', 0)
        if dy > 10:
            score += 20
        elif dy > 8:
            score += 15
        elif dy > 6:
            score += 10

        # P/VP factor (closer to 1 is better)
        p_vp = fii_data.get('p_vp', 1)
        if 0.8 <= p_vp <= 1.2:
            score += 15
        elif 0.6 <= p_vp <= 1.4:
            score += 10

        # Vacancy factor (lower is better)
        vacancy = fii_data.get('vacancia', 0)
        if vacancy < 5:
            score += 15
        elif vacancy < 10:
            score += 10

        # Volume factor (higher liquidity is better)
        volume = fii_data.get('volume_diario', 0)
        if volume > 1000000:
            score += 10
        elif volume > 500000:
            score += 5

        # Ensure score bounds
        score = max(0, min(100, score))

        return {
            "score": round(score, 1),
            "recommendation": self._get_recommendation(score),
            "justification": "Análise baseada em regras de negócio (modelo ML indisponível)"
        }

    def _get_recommendation(self, score):
        """Get recommendation based on score"""
        if score >= 80:
            return "comprar"
        elif score >= 60:
            return "manter"
        else:
            return "evitar"

    def _generate_justification(self, fii_data, score):
        """Generate human-readable justification"""
        justifications = []

        dy = fii_data.get('dividend_yield', 0)
        if dy > 8:
            justifications.append(f"Dividend yield atrativo de {dy}%")
        elif dy < 5:
            justifications.append(f"Dividend yield baixo de {dy}%")

        p_vp = fii_data.get('p_vp', 1)
        if p_vp < 0.9:
            justifications.append("Possivelmente subvalorizado (P/VP baixo)")
        elif p_vp > 1.1:
            justifications.append("Possivelmente sobrevalorizado (P/VP alto)")

        vacancy = fii_data.get('vacancia', 0)
        if vacancy < 5:
            justifications.append("Baixa vacância física")
        elif vacancy > 15:
            justifications.append("Alta vacância física")

        if not justifications:
            justifications.append("Indicadores dentro da média do mercado")

        return "; ".join(justifications)

analyzer = FiiAnalyzer()

@app.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "models_loaded": {
            "price_model": price_model is not None,
            "attractiveness_model": attractiveness_model is not None
        }
    })

@app.route('/predict/<codigo>', methods=['POST'])
def predict_fii(codigo):
    """Predict FII future price"""
    try:
        data = request.get_json()

        if not data:
            return jsonify({"error": "No data provided"}), 400

        days_ahead = data.get('days_ahead', 30)

        prediction = analyzer.predict_price(data, days_ahead)

        if "error" in prediction:
            return jsonify(prediction), 500

        return jsonify({
            "codigo": codigo,
            "prediction": prediction,
            "model_version": "1.0.0"
        })

    except Exception as e:
        logger.error(f"Error in /predict/{codigo}: {e}")
        return jsonify({"error": str(e)}), 500

@app.route('/analyze/<codigo>', methods=['POST'])
def analyze_fii(codigo):
    """Complete FII analysis"""
    try:
        data = request.get_json()

        if not data:
            return jsonify({"error": "No data provided"}), 400

        user_profile = data.get('user_profile')

        attractiveness = analyzer.calculate_attractiveness_score(data, user_profile)

        # Get price prediction for next 30 days
        price_prediction = analyzer.predict_price(data, 30)

        # Calculate additional metrics
        additional_metrics = {
            "volatility": calculate_volatility(data),
            "sharpe_ratio": calculate_sharpe_ratio(data),
            "risk_level": get_risk_level(data)
        }

        return jsonify({
            "codigo": codigo,
            "attractiveness": attractiveness,
            "price_prediction": price_prediction,
            "additional_metrics": additional_metrics,
            "analysis_timestamp": datetime.now().isoformat()
        })

    except Exception as e:
        logger.error(f"Error in /analyze/{codigo}: {e}")
        return jsonify({"error": str(e)}), 500

def calculate_volatility(fii_data):
    """Calculate price volatility (placeholder)"""
    # In production, calculate based on historical data
    return round(np.random.uniform(0.1, 0.5), 3)

def calculate_sharpe_ratio(fii_data):
    """Calculate Sharpe ratio (placeholder)"""
    # In production, calculate based on returns vs risk-free rate
    return round(np.random.uniform(0.5, 2.0), 2)

def get_risk_level(fii_data):
    """Determine risk level"""
    vacancy = fii_data.get('vacancia', 0)
    p_vp = fii_data.get('p_vp', 1)

    if vacancy > 15 or p_vp > 1.3:
        return "alto"
    elif vacancy > 10 or p_vp > 1.1:
        return "medio"
    else:
        return "baixo"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
