### Data Model Implementation

Implemented three Django models: Category, Tag and Product.

**Design decisions:**

- Utilised Django's automatically generated primary keys.
- Enforced unique category and tag names.
- Permitted duplicate product names to accommodate product variations.
- Established a mandatory many-to-one relationship between products and categories.
- Used `models.PROTECT` to prevent deletion of categories referenced by products through the ORM.
- Established an optional many-to-many relationship between products and tags.
- Utilised Django's automatically managed junction table rather than introducing an unnecessary intermediary model.

**Validation:**

Generated the initial migration and inspected the underlying SQL using `sqlmigrate`. Confirmed that the migration contains the expected tables, foreign keys, uniqueness constraints and relationship indexes.