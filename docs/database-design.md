# Database Design

## 1. Overview

The database supports a product catalogue containing products, categories and reusable classification tags.

The design prioritises normalisation, referential integrity, simplicity and maintainability.

## 2. Conceptual Data Model

### Category

Represents a primary classification of products.

### Product

Represents an individual catalogue entry rather than a physical inventory unit.

### Tag

Represents reusable metadata that provides additional product classification and filtering capabilities.

## 3. Entity Relationship Diagram

```mermaid
erDiagram
    CATEGORY ||--o{ PRODUCT : contains
    PRODUCT ||--o{ PRODUCT_TAG : has
    TAG ||--o{ PRODUCT_TAG : classifies

    CATEGORY {
        integer id PK
        string name UK
    }

    PRODUCT {
        integer id PK
        string product_code UK
        string name
        text description
        string manufacturer
        integer category_id FK
    }

    TAG {
        integer id PK
        string name UK
    }

    PRODUCT_TAG {
        integer product_id FK
        integer tag_id FK
    }
```

The associative table must enforce uniqueness across the product and tag combination.

The physical implementation of the associative table will be managed by Django.

## 4. Logical Data Dictionary

### Category

| Attribute | Type | Constraint |
|---|---|---|
| id | Integer | Primary key |
| name | String | Required, unique |

### Product

| Attribute | Type | Constraint |
|---|---|---|
| id | Integer | Primary key |
| product_code | String | Required, unique |
| name | String | Required |
| description | Text | Required |
| manufacturer | String | Optional |
| category_id | Integer | Foreign key, required |

### Tag

| Attribute | Type | Constraint |
|---|---|---|
| id | Integer | Primary key |
| name | String | Required, unique |

### Product_Tag

| Attribute | Type | Constraint |
|---|---|---|
| product_id | Integer | Foreign key |
| tag_id | Integer | Foreign key |

The combination of product_id and tag_id must be unique.

## 5. Business Rules

1. Each product must belong to exactly one category.
2. A category may contain zero or more products.
3. A product may have zero or more tags.
4. A tag may be associated with zero or more products.
5. Categories containing products cannot be deleted.
6. Category names and tag names must be unique.
7. Products may share the same name.
8. Product codes must uniquely identify catalogue entries.
9. Duplicate product-tag associations are not permitted.

## 6. Normalisation

The database separates product, category and tag attributes into their relevant entities.

Category names are not duplicated within product records.

Many-to-many relationships are resolved through an associative table, avoiding repeating groups or storing multiple tags within a single product attribute.

## 7. Physical Implementation

The logical schema will be implemented using Django models and the Django ORM.

The initial database engine will be SQLite.

Field lengths, physical constraints, deletion behaviour and generated table definitions will be documented and validated during implementation.

## 8. Design Status

Conceptual and logical design completed.

Physical implementation pending.

Product code and manufacturer attributes are proposed extensions to the core catalogue model and will be reviewed against the assessment requirements before implementation.