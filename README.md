# Medical Insurance Charges Predictor

A machine learning web application that predicts an individual's annual medical insurance charges from personal details such as age, BMI, smoking status and region.

The trained scikit-learn pipeline is served through a **FastAPI** backend and used by a **Streamlit** frontend.

---

## Features

- Predicts medical insurance charges from 6 input features
- End-to-end scikit-learn `Pipeline` (preprocessing + model saved together), so raw input can be passed straight to the model
- REST API built with FastAPI, with request validation using Pydantic
- Interactive Streamlit frontend for entering details and viewing the prediction

---

## Dataset

The model is trained on a medical insurance dataset with the following columns:

| Column     | Type        | Description                                   |
|------------|-------------|-----------------------------------------------|
| `age`      | Numeric     | Age of the person                             |
| `sex`      | Categorical | `female` or `male`                            |
| `bmi`      | Numeric     | Body mass index                               |
| `children` | Numeric     | Number of dependents covered                  |
| `smoker`   | Categorical | `yes` or `no`                                 |
| `region`   | Categorical | `northeast`, `northwest`, `southeast`, `southwest` |
| `charges`  | Numeric     | **Target:** medical insurance cost billed     |

---

## Model

- **Algorithm:** Random Forest Regressor
- **Preprocessing (inside the pipeline):**
  - `StandardScaler` on numeric features (`age`, `bmi`, `children`)
  - `OneHotEncoder` on categorical features (`sex`, `smoker`, `region`)
- **Evaluation metrics:** R², MAE, MSE, RMSE
- The full pipeline is saved with `joblib` to `model/insurance_pipeline.joblib`

Training and experimentation are done in `my_model.ipynb`.

---

## Project Structure

```
medical_insurance/
├── model/
│   ├── insurance_pipeline.joblib   # Saved scikit-learn pipeline
│   └── predict.py                  # Loads the pipeline and makes predictions
├── app.py                          # FastAPI backend
├── frontend.py                     # Streamlit frontend
├── my_model.ipynb                  # Data exploration, training and evaluation
├── requirements.txt                # Python dependencies
└── README.md
```

---

## Tech Stack

- Python
- pandas, NumPy
- scikit-learn
- joblib
- FastAPI, Uvicorn, Pydantic
- Streamlit, Requests

---

## Installation

1. **Clone the repository**

   ```bash
git clone https://github.com/nischal-027/medical-insurance-premium-prediction.git
```

Navigate to the project directory:

```bash
cd medical-insurance-premium-prediction
```

2. **Create and activate a virtual environment**

   ```bash
   python -m venv venv

   # Windows
   venv\Scripts\activate

   # macOS / Linux
   source venv/bin/activate
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

> **Note:** The saved pipeline was created with a specific scikit-learn version. Use the version pinned in `requirements.txt` to avoid loading errors or warnings.

---

## Usage

### 1. Start the FastAPI backend

```bash
uvicorn app:app --reload
```

The API runs at `http://127.0.0.1:8000`.
Interactive API docs are available at `http://127.0.0.1:8000/docs`.

### 2. Start the Streamlit frontend

Open a second terminal (with the virtual environment activated):

```bash
streamlit run frontend.py
```

The app opens in your browser at `http://localhost:8501`.

---

## API Reference

### `POST /predict`

**Request body**

```json
{
  "age": 33,
  "sex": "male",
  "bmi": 22.7,
  "children": 0,
  "smoker": "no",
  "region": "northwest"
}
```

**Field validation**

| Field      | Rule                          |
|------------|-------------------------------|
| `age`      | integer, greater than 0 and less than 120 |
| `sex`      | `"female"` or `"male"`        |
| `bmi`      | float                         |
| `children` | integer, less than 4          |
| `smoker`   | `"no"` or `"yes"`             |
| `region`   | string (`northeast`, `northwest`, `southeast`, `southwest`) |

**Response**

```json
{
  "predicted_charges": 6500.25
}
```

---

## Results

Add your final evaluation metrics here after running the notebook:

| Metric | Value |
|--------|-------|
| R²     | 0.83 |
| MAE    | 2,728.35 |
| RMSE   | 5,029.84 |

---

## Future Improvements

- Hyperparameter tuning and comparison with other models (Gradient Boosting, XGBoost)
- Log-transform of the target to handle skewed charges
- Docker support for easy deployment
- Deploy the API and frontend to the cloud

---

## Disclaimer

This project is for educational purposes only. Predictions are estimates based on a sample dataset and should not be used as real insurance quotes.

---

## Author

**Nischal Acharya**
