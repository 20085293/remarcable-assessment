# Development Log

**Author:** Stephen Nolan  
**Project commenced:** 7 December 2026

## 001 — Development Environment Configuration

### Objective

Establish a reliable local development environment on a newly configured Windows laptop.

### Implementation

- Installed Visual Studio Code.
- Installed Python 3.13.17.
- Installed Git.
- Configured Windows environment variables.
- Created the project directory.
- Initialised a local Git repository.

### Challenges Encountered

Python was successfully installed, but the interpreter could not initially be resolved through PowerShell.

The Python launcher was used to verify the installation and locate the executable. Inspection of the PATH environment variable identified that the Python launcher directory was present, but the interpreter directory was missing.

The relevant directories were added to PATH and executable resolution was subsequently verified.

A similar PATH resolution issue was encountered and resolved following the installation of Git.

### Learning

Windows executable resolution depends on the directories available through PATH. Machine, user and process environment variables have distinct scopes, and existing terminal sessions may not automatically inherit configuration changes.

## 002 — Dependency Management

### Design Decision

Use a dedicated Python virtual environment for the application.

### Rationale

- Manage and stabilise project-specific dependencies.
- Avoid conflicts with globally installed Python packages.
- Reduce unnecessary dependencies and repository bloat.
- Explicitly define the runtime dependencies of the application.
- Enable other developers to bootstrap the application efficiently.
- Improve reproducibility across development environments.

The virtual environment will not be committed to Git. Instead, exact package versions will be recorded in requirements.txt.

Virtual environments provide dependency isolation rather than operating system-level security isolation.

### Implementation

Django 5.2 was installed within the virtual environment.

The resulting dependencies were inspected and recorded:

| Package | Version |
|---|---|
| Django | 5.2.20 |
| asgiref | 3.13.0 |
| sqlparse | 0.6.1 |
| tzdata | 2026.6 |

### Learning

Framework installation introduces transitive dependencies required to support its underlying functionality.

Recording resolved package versions improves the reproducibility of the development environment.

## 003 — Technology Selection

### Decisions

- Python as the application programming language.
- Django 5.2 LTS as the web application framework.
- SQLite as the initial relational database.
- Django templates, HTML and CSS for the frontend.
- Git and GitHub for version control and repository hosting.

### Rationale

The assessment represents a relatively small relational web application. The selected technologies support the required functionality without introducing unnecessary infrastructure or framework complexity.

External database servers, containerisation and standalone frontend frameworks are not currently required.

## 004 — Requirements Analysis

### Core Functionality

- Product catalogue management.
- Product categorisation.
- Product tagging.
- Administration of catalogue data.
- Description-based product searching.
- Category-based filtering.
- Tag-based filtering.
- Combined searching and filtering.

### Domain Assumptions

A product represents a catalogue entry rather than an individual physical inventory unit.

A tag represents reusable classification metadata rather than a physical product label.

Inventory tracking, taxation, procurement and order processing are outside the current scope.

## 005 — Database Relationships

### Category and Product

A one-to-many relationship will exist between Category and Product.

A category may contain multiple products, while each product belongs to exactly one category.

### Product and Tag

A many-to-many relationship will exist between Product and Tag.

A product may have multiple tags, and each tag may be associated with multiple products.

An associative table will resolve this relationship.

### Considered Alternative

A recursive, self-referencing category relationship was considered to support hierarchical categories and subcategories.

Although this could improve catalogue classification in a larger application, it has been deferred to avoid unnecessary complexity.

## 006 — Data Integrity and Normalisation

### Referential Integrity

Prevent deletion of categories while products reference them.

Products must first be reassigned or removed before the associated category can be deleted.

This avoids unintended cascading product deletion.

### Normalisation

Attributes should be maintained against the entities to which they belong.

Category names will not be duplicated within product records. Products will instead reference categories through a foreign key.

This reduces redundant data and prevents inconsistencies when category names are updated.

### Uniqueness

- Category names must be unique.
- Tag names must be unique.
- Duplicate product names are permitted.
- Product codes are proposed as unique business identifiers.

Different manufacturers may produce products with identical names. Manufacturer information is therefore proposed as an additional product attribute.

A separate manufacturer entity has been considered but is not currently necessary.

## 007 — Search and Filtering Behaviour

### Design Decision

Apply OR logic within filter groups and AND logic between different filter groups.

### Example

Selecting Commercial and Heavy Duty tags should return products associated with either tag.

Combining a category selection with a tag selection should return products satisfying both filtering conditions.

Because products belong to exactly one category, selecting multiple categories would use OR logic rather than requiring products to belong to multiple categories simultaneously.

### Future Consideration

A configurable match-any or match-all tag filtering option could be introduced if required.

## 008 — Application Architecture

### Design Decision

Implement a single Django application named catalog within a Django project named config.

### Rationale

Products, categories and tags belong to the same functional domain.

A single cohesive application:

- Reduces unnecessary cross-application dependencies.
- Supports a conventional Django project structure.
- Improves readability for other developers.
- Reduces complexity while becoming familiar with Django.
- Allows functionality to be modularised through dedicated modules, classes and reusable functions.

### Considered Alternative

Separate Django applications for products, categories and tags were considered.

This approach may be beneficial where functionality belongs to distinct business domains or requires independent reuse. However, it would introduce unnecessary complexity for the current assessment.

## 009 — Potential Future Enhancements

The following enhancements were considered but deferred:

- Hierarchical categories.
- Related categories.
- Dedicated manufacturer management.
- Product pricing.
- Tax classifications.
- Inventory management.
- Configurable tag matching behaviour.

The immediate priority is to implement the assessment requirements correctly before introducing additional functionality.

## Next Development Stage

- Establish remote repository hosting.
- Generate the Django project and application boilerplate.
- Examine the generated application structure.
- Translate the logical database design into Django models.
- Validate the physical database implementation.

## Search Design and ORM Implementation

The search functionality was initially designed independently of the framework by identifying the required relational operations and expected behaviour.

### Functional Requirements

Given an optional description keyword, category and collection of tags:

1. Begin with the complete product catalogue.
2. Apply each supplied filtering criterion independently.
3. Combine different filter types using AND logic.
4. Match at least one selected tag using OR logic.
5. Eliminate duplicate products arising from many-to-many relationships.
6. Return the results in alphabetical order.

### Illustrative SQL Equivalent

For a search containing the keyword "drill", the category "Power Tools" and either the Cordless or Professional tag, the equivalent relational operation can be represented as:

```sql
SELECT DISTINCT p.*
FROM products_product AS p
JOIN products_category AS c
    ON p.category_id = c.id
JOIN products_product_tags AS pt
    ON p.id = pt.product_id
JOIN products_tag AS t
    ON pt.tag_id = t.id
WHERE LOWER(p.description) LIKE '%drill%'
    AND c.name = 'Power Tools'
    AND t.name IN ('Cordless', 'Professional')
ORDER BY p.name;
```

The Django ORM provides an abstraction over these relational operations:

```python
Product.objects.filter(
    description__icontains="drill",
    category__name="Power Tools",
    tags__name__in=["Cordless", "Professional"]
).distinct().order_by("name")
```

The SQL above illustrates the logical equivalent rather than the exact database-specific SQL generated by Django.

### Implementation Decisions

Independent conditional statements were selected so that users can apply any combination of filters without requiring a description keyword.

The QuerySet is constructed incrementally, benefiting from Django's lazy evaluation.

Category relationships are retrieved using `select_related()`, and many-to-many tag relationships are retrieved using `prefetch_related()` to address the N+1 query problem.

### Reproducibility

Catalogue records were populated using the Django administration interface and exported into a JSON fixture. Database migrations and dependency definitions are maintained in source control so another developer can recreate the application environment without distributing a local database containing administrative credentials.

### Search Behaviour Investigation

During manual testing, searching for the keyword "drill" returned one product instead of the two expected products.

To isolate the issue, separate Django ORM queries were executed through the Django shell against the product name and description fields.

The name-based query returned two products, while the description-based query returned one. Inspection of the underlying records identified a spelling error in the Bosch Hammer Drill description.

The investigation confirmed that the description-based filtering logic was functioning as intended.

### Learning

Unexpected application behaviour does not necessarily indicate a software defect. Validating underlying data independently of application logic helps isolate the root cause and prevents unnecessary code changes.

The application was validated through manual browser testing and a suite of 12 automated Django tests covering catalogue accessibility, description searching, category filtering, multiple tag selection, duplicate prevention, combined filters, empty results, alphabetical ordering, optional tags, relational integrity and filter retention.

All 12 automated tests passed successfully. Django's system checks also completed without issues, and no outstanding model migrations were detected.