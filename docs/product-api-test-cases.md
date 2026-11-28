# Test Cases – Product Module, API Layer

- **API under test:** `https://api.practicesoftwaretesting.com` (OpenAPI 5.0.0, tags Product and Product Spec)
- **Scope:** Product listing, search, related products, product create/update/delete, and product specs (create, read, update, delete) plus the spec name list
- **Out of scope:** Page display and interaction (UI layer); cross-module business flows (E2E layer); `/reports/top10-purchased-products` under the Report tag
- **Data conventions:**
  - Product IDs are 26-character ULID strings (e.g. `01M883FHGRPMHEXQG54S0BY1AQ`), not integers
  - Write operations (POST, PUT, PATCH, DELETE) run only in the test environment, never against the public address
  - Endpoints requiring authentication use an admin token; authentication-failure cases send no token or an invalid token
- **Test design techniques:** Equivalence Partitioning (EP), Boundary Value Analysis (BVA), Error Guessing (EG)
- **Convention:** Expected status codes or fields marked [TBC] are not explicitly specified in the spec; confirm by testing in the test environment first

---

## 1. Product List – GET /products

| ID | Title | Technique | Request | Expected Result |
|---|---|---|---|---|
| API-LIST-001 | Request without parameters returns paginated structure | Functional | `GET /products` | 200; response contains `current_page`, `data`, `from`, `last_page`, `per_page`, `to`, `total` |
| API-LIST-002 | Each product contains the required fields | Functional | `GET /products` | Each element of `data` contains `id`, `name`, `description`, `price`, `is_location_offer`, `is_rental`, `in_stock`, `co2_rating`, `is_eco_friendly`, `brand`, `category`, `product_image` |
| API-LIST-003 | `in_stock` is a boolean | Functional | `GET /products` | Each product's `in_stock` is `true` or `false` |
| API-LIST-004 | `id` is a 26-character string | Functional | `GET /products` | Each `id` is a 26-character string |
| API-LIST-005 | `page=1` returns the first page | BVA (lower bound) | `GET /products?page=1` | 200; `current_page` is 1 |
| API-LIST-006 | Request the last page | BVA (upper bound) | `GET /products?page={last_page}` | 200; `current_page` equals `last_page` |
| API-LIST-007 | Request a page beyond the last page | BVA (above upper bound) | `GET /products?page={last_page + 1}` | 200 with empty `data` [TBC: or 404] |
| API-LIST-008 | Handling of `page=0` | BVA (below lower bound) | `GET /products?page=0` | Returns 422 or falls back to first page [TBC] |
| API-LIST-009 | Handling of negative `page` | BVA (below lower bound) | `GET /products?page=-1` | Returns 422 or falls back to first page [TBC] |
| API-LIST-010 | Handling of non-numeric `page` | EG | `GET /products?page=abc` | Returns 422 or falls back to first page [TBC] |
| API-LIST-011 | Filter by a valid brand ID | EP | `GET /products?by_brand={valid brand ID}` | 200; every product's `brand.id` equals that ID |
| API-LIST-012 | Filter by a non-existent brand ID | EP | `GET /products?by_brand={non-existent ID}` | 200 with empty `data` |
| API-LIST-013 | Filter by a valid category ID | EP | `GET /products?by_category={valid category ID}` | 200; every product's `category.id` belongs to that category [TBC: whether subcategories are included] |
| API-LIST-014 | Filter by a non-existent category ID | EP | `GET /products?by_category={non-existent ID}` | 200 with empty `data` |
| API-LIST-015 | `is_rental=1` returns only rental products | DT | `GET /products?is_rental=1` | 200; every product has `is_rental` as `true` |
| API-LIST-016 | `is_rental=0` returns only non-rental products | DT | `GET /products?is_rental=0` | 200; every product has `is_rental` as `false` |
| API-LIST-017 | Handling of an invalid `is_rental` value | EG | `GET /products?is_rental=yes` | Returns 422 or ignores the parameter [TBC] |
| API-LIST-018 | Price range includes both endpoint values | BVA | `GET /products?between=price,10,30` | 200; every product's price is between 10 and 30 (inclusive of 10 and 30) |
| API-LIST-019 | Price range with lower bound equal to upper bound | BVA | `GET /products?between=price,10,10` | 200; only products priced at 10 are returned |
| API-LIST-020 | Price range with lower bound greater than upper bound | BVA (invalid) | `GET /products?between=price,30,10` | Returns 422 or empty result [TBC] |
| API-LIST-021 | Price range with non-numeric value | EG | `GET /products?between=price,abc,30` | Returns 422 or ignores it [TBC] |
| API-LIST-022 | Price range with missing parameter | EG | `GET /products?between=price,10` | Returns 422 or ignores it [TBC] |
| API-LIST-023 | Sort by name ascending | Functional | `GET /products?sort=name,asc` | 200; `name` is in alphabetical ascending order |
| API-LIST-024 | Sort by name descending | Functional | `GET /products?sort=name,desc` | 200; `name` is in alphabetical descending order |
| API-LIST-025 | Sort by price ascending | Functional | `GET /products?sort=price,asc` | 200; `price` is non-decreasing |
| API-LIST-026 | Sort by price descending | Functional | `GET /products?sort=price,desc` | 200; `price` is non-increasing |
| API-LIST-027 | Non-existent sort column | EG | `GET /products?sort=color,asc` | Returns 422 or ignores it [TBC] |
| API-LIST-028 | Combined filter: brand and price range | Combination | `GET /products?by_brand={valid brand ID}&between=price,10,50` | 200; results satisfy both the brand and price conditions |
| API-LIST-029 | Combined filter: category, sort, and pagination | Combination | `GET /products?by_category={valid category ID}&sort=price,asc&page=2` | 200; results belong to the category, are sorted by price ascending, and are on page 2 |
| API-LIST-030 | Combined filter produces empty result | Combination | Choose a brand and price range combination with no overlapping products | 200 with empty `data`; `total` is 0 |

## 2. HTTP QUERY Method

| ID | Title | Technique | Request | Expected Result |
|---|---|---|---|---|
| API-QRY-001 | Query products with QUERY method and JSON body | Functional | `QUERY /products`, `Content-Type: application/json` | 200; results match the equivalent GET query [TBC: request body field names] |
| API-QRY-002 | QUERY method with unsupported media type | EP | `QUERY /products`, `Content-Type: text/plain` | 415 |
| API-QRY-003 | QUERY search with unsupported media type | EP | `QUERY /products/search`, `Content-Type: text/plain` | 415 |
| API-QRY-004 | QUERY search with JSON body | Functional | `QUERY /products/search`, `Content-Type: application/json` | 200; results match `GET /products/search?q=...` [TBC: request body field names] |

## 3. Product Search – GET /products/search

| ID | Title | Technique | Request | Expected Result |
|---|---|---|---|---|
| API-SRCH-001 | Search with matching results | Functional | `GET /products/search?q={matching keyword}` | 200; returned names or descriptions contain the keyword [TBC: matching rules] |
| API-SRCH-002 | Search with no matching results | EP | `GET /products/search?q=zzzzzz nonexistent` | 200 with empty `data` |
| API-SRCH-003 | Missing `q` parameter | EG | `GET /products/search` | Returns 422 |
| API-SRCH-004 | `q` is an empty string | BVA (below lower bound) | `GET /products/search?q=` | Returns 422 [TBC] |
| API-SRCH-005 | `q` is 3 characters long | BVA (lower bound) | `GET /products/search?q=abc` | 200 |
| API-SRCH-006 | `q` is 2 characters long | BVA (below lower bound) | `GET /products/search?q=ab` | The story requires 3 to 40 characters. Actual test (2026-11-24): this request returns 200, **to be recorded as a defect candidate**; expected to return 422 [TBC: whether enforced at API level] |
| API-SRCH-007 | `q` is 40 characters long | BVA (upper bound) | `GET /products/search?q={40 characters}` | 200 |
| API-SRCH-008 | `q` is 41 characters long | BVA (above upper bound) | `GET /products/search?q={41 characters}` | Actual test returns 200; **to be recorded as a defect candidate**; expected to return 422 [TBC] |
| API-SRCH-009 | Paginated search results | Functional | `GET /products/search?q={keyword}&page=1` | 200; returns paginated structure |

## 4. Related Products – GET /products/{productId}/related

| ID | Title | Technique | Request | Expected Result |
|---|---|---|---|---|
| API-REL-001 | Valid product returns array of related products | Functional | `GET /products/{valid ID}/related` | 200; returns product array; each element has the same structure as the product list |
| API-REL-002 | Related products do not include the product itself | Functional | `GET /products/{valid ID}/related` | Returned product IDs do not include `{valid ID}` [TBC: business rule] |
| API-REL-003 | Non-existent product ID | EP | `GET /products/01ZZZZZZZZZZZZZZZZZZZZZZZZ/related` | 404 |
| API-REL-004 | Malformed product ID | EG | `GET /products/1/related` | 404 |

## 5. Single Product – GET /products/{productId}

| ID | Title | Technique | Request | Expected Result |
|---|---|---|---|---|
| API-DET-001 | Valid ID returns complete product information | Functional | `GET /products/{valid ID}` | 200; fields match the list; `id` matches the request |
| API-DET-002 | Non-existent ULID | EP | `GET /products/01ZZZZZZZZZZZZZZZZZZZZZZZZ` | 404 |
| API-DET-003 | Integer-form ID | EG | `GET /products/1` | 404 (expected, since IDs are ULIDs) |
| API-DET-004 | ID shorter than 26 characters | BVA (below lower bound) | `GET /products/01M883FHG` | 404 |
| API-DET-005 | ID longer than 26 characters | BVA (above upper bound) | `GET /products/{26-character ID}0` | 404 |
| API-DET-006 | ID containing invalid characters | EG | `GET /products/!!!!` | 404 or 422 [TBC] |
| API-DET-007 | Location discount field | Functional | `GET /products/{location-discount product ID}` | 200; `is_location_offer` is `true`. Note: the product endpoint does not return the discounted price; verify discounts through the cart endpoint |

## 6. Create Product – POST /products

| ID | Title | Technique | Request | Expected Result |
|---|---|---|---|---|
| API-CRE-001 | Unauthenticated create is rejected | DT | `POST /products`, no token, valid body | 401 |
| API-CRE-002 | Create with invalid token is rejected | DT | `POST /products`, invalid token | 401 |
| API-CRE-003 | Admin creates product successfully with valid body | Functional | Admin token; includes `name`, `description`, `price`, `category_id`, `brand_id`, `product_image_id`, `is_location_offer`, `is_rental`, `co2_rating` | 200; response contains a new `id`; fields match the request |
| API-CRE-004 | Missing required field `name` | EG | Admin token; `name` omitted | 422 |
| API-CRE-005 | Price of 0 | BVA (lower bound) | Price is 0 | 200 or 422 [TBC: whether price 0 is allowed] |
| API-CRE-006 | Negative price | BVA (below lower bound) | Price is -1 | 422 |
| API-CRE-007 | Non-numeric price | EG | Price is "abc" | 422 |
| API-CRE-008 | Reference a non-existent `category_id` | EG | `category_id` is a non-existent value | 422 |
| API-CRE-009 | Reference a non-existent `brand_id` | EG | `brand_id` is a non-existent value | 422 |
| API-CRE-010 | `is_rental` as boolean | EP | `is_rental` is true | 200; new product has `is_rental` as true |
| API-CRE-011 | `in_stock` cannot be set from request body | Functional | Request body includes `in_stock: false` | Field is ignored, or returns 422 [TBC]; `ProductRequest` spec has no such field |

## 7. Update Product – PUT / PATCH /products/{productId}

| ID | Title | Technique | Request | Expected Result |
|---|---|---|---|---|
| API-UPD-001 | Unauthenticated update is rejected | DT | `PUT /products/{valid ID}`, no token | 401 |
| API-UPD-002 | Admin fully updates product successfully | Functional | `PUT /products/{valid ID}`, complete body, name changed | 200; subsequent GET returns the new name |
| API-UPD-003 | Full update missing required field | EG | `PUT`, `price` omitted | 422 |
| API-UPD-004 | Partial update succeeds | Functional | `PATCH /products/{valid ID}`, only `price` included | 200; price is updated; other fields unchanged |
| API-UPD-005 | Partial update with negative price | BVA (below lower bound) | `PATCH`, `price` is -1 | 422 |
| API-UPD-006 | Update a non-existent product | EP | `PUT /products/01ZZZZZZZZZZZZZZZZZZZZZZZZ` | 404 |
| API-UPD-007 | Update is reflected in the list | Functional | After changing the name, `GET /products?by_brand=...` | The name in the list is the new value |

## 8. Delete Product – DELETE /products/{productId}

| ID | Title | Technique | Request | Expected Result |
|---|---|---|---|---|
| API-DEL-001 | Unauthenticated delete is rejected | DT | `DELETE /products/{valid ID}`, no token | 401 |
| API-DEL-002 | Admin deletes a product not referenced elsewhere | Functional | Admin token; product is not in any cart or invoice | 204; subsequent GET returns 404 |
| API-DEL-003 | Delete a non-existent product | EP | `DELETE /products/01ZZZZZZZZZZZZZZZZZZZZZZZZ` | 404 |
| API-DEL-004 | Delete a product referenced by a cart | DT | Product has been added to a cart | 409 |
| API-DEL-005 | Delete the same product twice | EG | Same ID deleted twice in a row | First returns 204; second returns 404 |

## 9. Product Spec

| ID | Title | Technique | Request | Expected Result |
|---|---|---|---|---|
| API-SPEC-001 | Get product spec list | Functional | `GET /products/{valid ID}/specs` | 200; returns spec array; each item contains `id`, `product_id`, `spec_name`, `spec_value`, `spec_unit` |
| API-SPEC-002 | Get spec list for non-existent product | EP | `GET /products/01ZZZZZZZZZZZZZZZZZZZZZZZZ/specs` | 404 or 200 with empty list [TBC] |
| API-SPEC-003 | Get a single spec | Functional | `GET /products/{valid ID}/specs/{valid specId}` | 200; `id` matches the request |
| API-SPEC-004 | Get a non-existent spec | EP | `GET /products/{valid ID}/specs/0` | 404 |
| API-SPEC-005 | Unauthenticated spec create is rejected | DT | `POST /products/{valid ID}/specs`, no token | 401 |
| API-SPEC-006 | Admin creates spec successfully | Functional | Admin token; `spec_name`, `spec_value`, `spec_unit` all valid | 201; returns new spec; `product_id` matches the request |
| API-SPEC-007 | Spec create missing `spec_name` | EG | Admin token; `spec_name` omitted | 422 |
| API-SPEC-008 | Empty `spec_unit` | BVA | `spec_unit` is null | 201 or 422 [TBC: whether required] |
| API-SPEC-009 | Spec update succeeds | Functional | `PUT /products/{valid ID}/specs/{specId}`, change `spec_value` | 200; subsequent GET returns the new value |
| API-SPEC-010 | Unauthenticated spec update is rejected | DT | `PUT`, no token | 401 |
| API-SPEC-011 | Spec delete succeeds | Functional | Admin token | 204; subsequent GET returns 404 |
| API-SPEC-012 | Unauthenticated spec delete is rejected | DT | `DELETE`, no token | 401 |
| API-SPEC-013 | Get all spec names and values | Functional | `GET /product-specs/names` | 200; returns array; each item contains `name`, `values` (array), and `unit` |
| API-SPEC-014 | Values in spec name list have no duplicates | Functional | `GET /product-specs/names` | No duplicate entries in `values` for the same `name` [TBC] |
