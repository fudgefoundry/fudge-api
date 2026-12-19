
from pathlib import Path
import json

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, ConfigDict, Field, ValidationError


# --------------------------------------------------
# Paths
# --------------------------------------------------

BASE_DIR = Path(__file__).parent
DATA_DIR = BASE_DIR / "data"
DATA_FILE = DATA_DIR / "products.json"
STOCK_FILE = DATA_DIR / "stock.json"
IMAGE_DIR = BASE_DIR / "images"


# --------------------------------------------------
# API
# --------------------------------------------------

app = FastAPI(
    title="Fudge Factory API",
    description="Product and order services for the Fudge Factory demo shop.",
    version="0.3.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "http://localhost:4173",
        "http://127.0.0.1:4173"

    ],
    allow_credentials=False,
    allow_methods=["GET"],
    allow_headers=["*"],
)

app.mount(
    "/images",
    StaticFiles(directory=IMAGE_DIR),
    name="images"
)


# --------------------------------------------------
# Data models
# --------------------------------------------------

class ProductVariant(BaseModel):
    model_config = ConfigDict(extra="forbid")

    id: str = Field(min_length=1)
    sku: str = Field(min_length=1)
    weight: int = Field(gt=0)
    price: float = Field(gt=0)
    stock: int = Field(ge=0)



class Product(BaseModel):
    model_config = ConfigDict(extra="forbid")

    id: str = Field(min_length=1)
    name: str = Field(min_length=1)
    category: str = Field(min_length=1)
    description: str = Field(min_length=1)
    currency: str = Field(pattern=r"^[A-Z]{3}$")
    image: str = Field(min_length=1)

    ingredients: list[str]
    allergens: list[str]
    may_contain: list[str]
    storage_instructions: str = Field(min_length=1)

    variants: list[ProductVariant]



# --------------------------------------------------
# Data loading
# --------------------------------------------------

def read_json_file(file_path: Path):
    try:
        with file_path.open("r", encoding="utf-8") as file:
            return json.load(file)

    except FileNotFoundError as error:
        raise RuntimeError(
            f"Data file not found: {file_path.name}"
        ) from error

    except json.JSONDecodeError as error:
        raise RuntimeError(
            f"Invalid JSON in {file_path.name}: {error}"
        ) from error


def load_products() -> list[Product]:
    raw_products = read_json_file(DATA_FILE)
    stock_data = read_json_file(STOCK_FILE)

    if not isinstance(raw_products, list):
        raise RuntimeError("Product data must be a JSON array.")

    if not isinstance(stock_data, dict):
        raise RuntimeError("Stock data must be a JSON object.")

    products = []

    try:
        for product_data in raw_products:
            for variant in product_data.get("variants", []):
                variant_id = variant.get("id")

                if variant_id not in stock_data:
                    raise RuntimeError(
                        f"Missing stock information for variant: {variant_id}"
                    )

                variant["stock"] = stock_data[variant_id]

            products.append(Product.model_validate(product_data))

    except ValidationError as error:
        raise RuntimeError(
            f"Product data validation failed: {error}"
        ) from error

    return products


# --------------------------------------------------
# Endpoints
# --------------------------------------------------

@app.get("/api/health")
def health_check():
    return {"status": "healthy"}


@app.get("/api/products", response_model=list[Product])
def get_products():
    try:
        return load_products()

    except RuntimeError as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        ) from error


@app.get("/api/products/{product_id}", response_model=Product)
def get_product(product_id: str):
    try:
        products = load_products()

    except RuntimeError as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
        ) from error

    product = next(
        (item for item in products if item.id == product_id),
        None
    )

    if product is None:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    return product
