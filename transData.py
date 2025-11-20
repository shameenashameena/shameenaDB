import os
import pandas as pd
from pymongo import MongoClient
from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import OneHotEncoder
from rapidfuzz import process, fuzz
from dotenv import load_dotenv

# ---------------- Load environment variables ----------------
load_dotenv()
COSMOS_URI = os.getenv("COSMOS_URI")            # e.g., mongodb://<username>@<host>:10255
COSMOS_DB = os.getenv("dbName")
COLLECTION_RAW = os.getenv("COLLECTION_RAW")     # Collection1
COLLECTION_CLEAN = os.getenv("COLLECTION_CLEAN") # Collection2

# ---------------- Connect to Cosmos DB ----------------
# If your Cosmos DB is set up with username/password in URI:
client = MongoClient(COSMOS_URI)
db = client[dbName]
collection1 = db[COLLECTION_RAW]
collection2 = db[COLLECTION_CLEAN]

# ---------------- Fetch data from Collection1 ----------------
records = list(collection1.find())
df = pd.DataFrame(records)
print(f"Fetched {len(df)} records from {COLLECTION_RAW}")

# ---------------- Handle Nulls ----------------
df['category'] = df['category'].fillna('Unknown')
df['inStock'] = df['inStock'].fillna(False)

# ---------------- Predict missing 'price' using ML ----------------
train_price = df[df['price'].notnull()]
test_price = df[df['price'].isnull()]

if not test_price.empty:
    encoder = OneHotEncoder()
    X_train = encoder.fit_transform(train_price[['category']])
    y_train = train_price['price']

    X_test = encoder.transform(test_price[['category']])
    
    model = LinearRegression()
    model.fit(X_train, y_train)
    
    predicted_prices = model.predict(X_test)
    df.loc[df['price'].isnull(), 'price'] = predicted_prices

# ---------------- Remove Exact Duplicates ----------------
df = df.drop_duplicates(subset=['name', 'category', 'price'])

# ---------------- Load cleaned data into Collection2 ----------------
collection2.delete_many({})  # clear old cleaned data
collection2.insert_many(df.to_dict('records'))

print(f"Cleaned data loaded to {COLLECTION_CLEAN} ({len(df)} records)")
