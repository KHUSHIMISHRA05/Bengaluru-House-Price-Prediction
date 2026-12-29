
import unittest
import json
import os
import math


# ==========================================
# LOAD MODEL
# ==========================================

MODEL_PATH = os.path.join(
    os.path.dirname(__file__),
    "model",
    "model_parameters.json"
)


def load_model():

    with open(MODEL_PATH, "r") as file:
        model_data = json.load(file)

    return model_data


# ==========================================
# PREDICTION FUNCTION
# ==========================================

def predict_price(location, sqft, bhk, bath):

    model_data = load_model()

    intercept = model_data["intercept"]
    coefficients = model_data["coefficients"]
    columns = model_data["columns"]

    input_data = [0.0] * len(columns)

    input_data[0] = float(sqft)
    input_data[1] = float(bath)
    input_data[2] = float(bhk)

    if location in columns:
        input_data[columns.index(location)] = 1.0

    predicted_price = intercept + sum(
        c * x for c, x in zip(coefficients, input_data)
    )

    return predicted_price


# ==========================================
# AUTOMATED TEST CASES
# ==========================================

class TestHousePriceModel(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.model_data = load_model()

    def test_model_file_exists(self):

        self.assertTrue(os.path.exists(MODEL_PATH))

    def test_required_model_parameters(self):

        self.assertIn("intercept", self.model_data)
        self.assertIn("coefficients", self.model_data)
        self.assertIn("columns", self.model_data)

    def test_coefficient_length(self):

        self.assertEqual(
            len(self.model_data["coefficients"]),
            len(self.model_data["columns"])
        )

    def test_valid_location_exists(self):

        locations = self.model_data["columns"][3:]

        self.assertGreater(len(locations), 0)

    def test_prediction_is_numeric(self):

        location = self.model_data["columns"][3]

        result = predict_price(
            location=location,
            sqft=1000,
            bhk=2,
            bath=2
        )

        self.assertTrue(math.isfinite(result))

    def test_prediction_is_not_negative(self):

        location = self.model_data["columns"][3]

        result = predict_price(
            location=location,
            sqft=1000,
            bhk=2,
            bath=2
        )

        self.assertGreaterEqual(result, 0)


# ==========================================
# RUN TESTS
# ==========================================

if __name__ == "__main__":

    unittest.main(verbosity=2)
