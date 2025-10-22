import pickle
import json
import numpy as np
import os

__locations = None
__data_columns = None
__model = None


def get_estimated_price(location, sqft, bhk, bath):
    try:
        loc_index = __data_columns.index(location.lower())
    except Exception:
        loc_index = -1

    x = np.zeros(len(__data_columns))
    x[0] = sqft
    x[1] = bath
    x[2] = bhk
    if loc_index >= 0:
        x[loc_index] = 1

    return round(__model.predict([x])[0], 2)


def load_saved_artifacts():
    """Load model and columns.json from the `artifacts/` folder located next to this util.py.

    This makes loading robust regardless of the current working directory used to start the server.
    """
    print("loading saved artifacts...start")
    global __data_columns
    global __locations
    global __model

    base_dir = os.path.join(os.path.dirname(__file__), 'artifacts')

    columns_path = os.path.join(base_dir, 'columns.json')
    model_path = os.path.join(base_dir, 'banglore_home_prices_model.pickle')

    if not os.path.exists(columns_path):
        raise FileNotFoundError(f"columns.json not found at expected path: {columns_path}")
    if not os.path.exists(model_path):
        raise FileNotFoundError(f"model pickle not found at expected path: {model_path}")

    with open(columns_path, 'r', encoding='utf-8') as f:
        __data_columns = json.load(f)['data_columns']
        # first 3 columns are total_sqft, bath, bhk
        __locations = __data_columns[3:]

    if __model is None:
        with open(model_path, 'rb') as f:
            __model = pickle.load(f)

    print("loading saved artifacts...done")


def get_location_names():
    return __locations


def get_data_columns():
    return __data_columns


if __name__ == '__main__':
    load_saved_artifacts()
    print(get_location_names())
    print(get_estimated_price('1st Phase JP Nagar', 1000, 3, 3))
    print(get_estimated_price('1st Phase JP Nagar', 1000, 2, 2))
    print(get_estimated_price('Kalhalli', 1000, 2, 2))  # other location
    print(get_estimated_price('Ejipura', 1000, 2, 2))  # other location