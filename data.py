def create_product():
    """Generates 100 varied product documents and inserts them."""
    products = []
    
    # Define categories and some product names for variety
    categories = ["Electronics", "Soft Toys", "Home Decor", "Books", "Kitchenware", "Apparel"]
    product_names = [
        "Mouse", "Keyboard", "Headphones", "Ebook Reader", 
        "Plush Doll", "Robot Toy", "Vase", "Lamp", 
        "Coffee Mug", "Cookbook", "T-shirt", "Jacket"
    ]
    
    for i in range(100):
        
        # Randomly choose a name and category
        name_prefix = random.choice(product_names)
        category_name = random.choice(categories)
        
        # --- Randomly allow for NULL/None values ---
        
        # ~20% chance the 'name' will be None
        name_value = fake.catch_phrase() if random.random() > 0.2 else None
        
        # ~10% chance the 'price' will be None
        price_value = round(random.uniform(5.00, 299.99), 2) if random.random() > 0.1 else None
        
        # ~5% chance the 'inStock' field is completely missing (not None, just not included)
        in_stock_value = random.choice([True, False])

        # Construct the product document
        prod = {
            # Use the random name_value (can be None)
            "name": name_value,
            "category": category_name,
            # Use the random price_value (can be None)
            "price": price_value,
            "inStock": in_stock_value
        }
        
        # Remove 'inStock' randomly to show how to skip fields (different from None)
        if random.random() < 0.05:
             del prod["inStock"]
             
        products.append(prod)

    # Insert all 100 documents in a single batch operation
    result = collection.insert_many(products)
    
    print("-" * 50)
    print(f"✅ Successfully inserted {len(result.inserted_ids)} documents.")
    print(f"First 5 inserted IDs: {result.inserted_ids[:5]}")
    print("-" * 50)