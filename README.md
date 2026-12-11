# Remarcable | Django Product Catalogue

A product catalogue application developed for the Remarcable engineering take-home assessment.

The implementation focuses on relational data modelling, efficient database querying, maintainable application architecture and a straightforward user experience.

## Application Preview

![Product Catalogue](docs/screenshots/catalogue.png)

## Features

- Product, Category and Tag models with relational integrity
- Catalogue management through Django Admin
- Case-insensitive product description search
- Category filtering and multiple tag selection
- Combined filtering with duplicate prevention
- Alphabetical result ordering
- Persistent search and filter selections
- Responsive HTML and CSS interface
- Reproducible sample catalogue data

## Technology Stack

| Component | Technology |
|---|---|
| Backend | Python / Django |
| Database | SQLite |
| Data access | Django ORM |
| Presentation | HTML5, CSS3 and Django Template Language |
| Version control | Git and GitHub |

## Getting Started

### Clone the repository

```bash
git clone https://github.com/20085293/remarcable-assessment.git
cd remarcable-assessment
```

### Create a virtual environment

```bash
python -m venv .venv
```

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

macOS/Linux:

```bash
source .venv/bin/activate
```

### Install dependencies

```bash
python -m pip install -r requirements.txt
```

### Initialise the database

```bash
python manage.py migrate
```

### Load the sample catalogue

```bash
python manage.py loaddata sample_data
```

The sample catalogue was originally populated through Django Admin and subsequently exported as a JSON fixture to make the application reproducible.

### Run the application

```bash
python manage.py runserver
```

Product catalogue:

http://127.0.0.1:8000/product-list/

### Administration

Create a local administrator account:

```bash
python manage.py createsuperuser
```

Access the administration interface at:

http://127.0.0.1:8000/admin/

## Architecture

The application separates data modelling, request handling, URL routing and presentation into their respective Django components.

- `models.py` defines entities and relational constraints.
- `admin.py` registers models for catalogue management.
- `views.py` handles request parameters and database filtering.
- `urls.py` connects HTTP requests to application functionality.
- HTML templates and static CSS provide the presentation layer.

## Database Design

The application uses three primary entities:

- Category: A classification shared by multiple products.
- Product: A catalogue item containing a name, description and mandatory category.
- Tag: An optional supplementary classification associated with multiple products.

Django manages the intermediate junction table for the many-to-many relationship between products and tags.

### Key Design Decisions

- Category and tag names are unique to prevent redundant classifications.
- Product names are not unique, accommodating variations of similarly named products.
- Categories referenced by products are protected from deletion through the ORM.
- Tags remain optional.
- A flat category structure was selected to avoid unnecessary complexity.

## Search and Filtering

The application accepts optional description, category and tag parameters through HTTP GET requests.

Different filter types are combined using AND logic. Multiple selected tags are combined using OR logic.

QuerySets are constructed dynamically based on the supplied parameters. Duplicate products resulting from many-to-many joins are eliminated using `distinct()`.

HTTP GET was selected because searching is a read-only operation and filtered URLs can be bookmarked or shared.

## Performance Considerations

The application delegates filtering and ordering to the database rather than processing the entire catalogue in Python.

`select_related()` is used to retrieve associated categories, while `prefetch_related()` retrieves associated tags in bulk. This addresses unnecessary repeated database queries when rendering product information.

## Validation

The application was manually tested for individual and combined filters, case-insensitive searching, duplicate prevention, empty results, alphabetical ordering and filter retention.

The Django test runner can be executed using:

```bash
python manage.py test products --verbosity 2
```

## Future Considerations

The implementation intentionally remains aligned with the assessment scope.

Potential improvements for a production-scale catalogue include:

- Pagination for larger datasets
- Full-text search and database-specific indexing
- Configurable AND/OR tag matching
- Production-specific configuration and deployment

These were intentionally excluded to maintain a focused and maintainable implementation.

## Development Documentation

Additional architectural decisions and implementation notes are available in the `docs/` directory.

## Author

Stephen Nolan