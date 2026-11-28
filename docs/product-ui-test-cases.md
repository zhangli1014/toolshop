# Test Cases – Product Module, UI Layer

- **Application under test:** Practice Software Testing (frontend, e.g. `{UI_BASE}`; local development at `http://localhost:4200`)
- **Scope:** Frontend behavior of individual pages and components, including the home product grid, filter sidebar, search, category browse page, product detail page, rental product display, and the admin product management page
- **Out of scope:** Correctness of backend calculations (verified by the API layer) and complete cross-page business flows (verified by the E2E layer)
- **Requirement source:** User stories v5 (Product Overview, Product Detail, Rental Products, Browse Products by Category, Admin Dashboard)
- **Test design techniques:** Equivalence Partitioning (EP), Boundary Value Analysis (BVA), Decision Table (DT)
- **Convention:** Expected results marked [TBC] are not specified exactly in the documentation (no exact wording or behavior given); confirm against the actual page before finalizing

---

## 1. Home Product Grid

| ID | Title | Technique | Precondition | Steps | Expected Result |
|---|---|---|---|---|---|
| UI-GRID-001 | Product card shows image, name, and price | Functional | Open the home page; product count is greater than 0 | 1. Look at any product card | The card contains an image, a name, and a price; all three are non-empty |
| UI-GRID-002 | Clicking a card opens the product detail page | Functional | Home page is loaded | 1. Click any product card | Navigates to that product's detail page; the page name matches the card |
| UI-GRID-003 | No pagination control when products fit on one page | EP | Total product count does not exceed the page size (narrow results with filters) | 1. Look below the grid | Pagination control is not displayed |
| UI-GRID-004 | Pagination control shown when products exceed one page | EP | Total product count exceeds the page size | 1. Look below the grid | Pagination control is displayed |
| UI-GRID-005 | Clicking a page number refreshes the grid to that page's products | Functional | At least two pages of products exist | 1. Record the product names on page 1<br>2. Click page 2 | Grid content updates to page 2 products, which differ from page 1 |
| UI-GRID-006 | Out-of-stock product card shows "Out of stock" | DT | An out-of-stock product exists (`in_stock` is false) | 1. Find the out-of-stock product card | The card shows "Out of stock" |
| UI-GRID-007 | In-stock product card does not show the out-of-stock text | DT | An in-stock product exists (`in_stock` is true) | 1. Look at the in-stock product card | The card does not show "Out of stock" |
| UI-GRID-008 | Discounted product shows struck-through original price and discounted price | Functional | A location-based discount product exists, and the access location matches a supported city [TBC: how to simulate location] | 1. Look at the product card | Original price is shown with strikethrough; discounted price is shown below it |
| UI-GRID-009 | Product without discount shows only one price | DT | A product without a discount exists | 1. Look at the product card | Only one price is shown, with no strikethrough |

## 2. Search

| ID | Title | Technique | Precondition | Steps | Expected Result |
|---|---|---|---|---|---|
| UI-SRCH-001 | Search term of 3 characters can be submitted | BVA (lower bound) | Home page | 1. Enter a valid 3-character keyword<br>2. Submit | Search is submitted; grid shows matching results |
| UI-SRCH-002 | Search term of 2 characters cannot be submitted | BVA (below lower bound) | Home page | 1. Enter 2 characters<br>2. Try to submit | Search is not submitted; a validation message is shown [TBC: message wording] |
| UI-SRCH-003 | Search term of 40 characters can be submitted | BVA (upper bound) | Home page | 1. Enter 40 characters<br>2. Submit | Search is submitted |
| UI-SRCH-004 | Search term of 41 characters cannot be submitted | BVA (above upper bound) | Home page | 1. Enter 41 characters<br>2. Try to submit | Search is not submitted; a validation message is shown [TBC: message wording] |
| UI-SRCH-005 | Search results contain only matching products | Functional | Home page | 1. Enter a keyword with clear matches<br>2. Submit | Each product in the grid is related to the keyword in its name or description |
| UI-SRCH-006 | Empty state shown when no products match | EP | Home page | 1. Enter a keyword that matches no product<br>2. Submit | Grid is empty; a no-results message is shown [TBC: message wording] |
| UI-SRCH-007 | Submitting a search resets all selected filters | Functional | A category or brand is checked, and the price range is changed | 1. Submit a new search term | Category and brand checkboxes are cleared; price slider returns to default values |

## 3. Filter Sidebar

| ID | Title | Technique | Precondition | Steps | Expected Result |
|---|---|---|---|---|---|
| UI-FLT-001 | Sidebar shows category, brand, and price range filters | Functional | Home page | 1. Look at the sidebar | Category checkboxes (hierarchical), brand checkboxes, and price range slider are all displayed |
| UI-FLT-002 | Checking one category shows only products in that category | Functional | Home page | 1. Check one category | All products in the grid belong to that category |
| UI-FLT-003 | Checking multiple categories shows the union of selected categories | Functional | Home page | 1. Check two categories | Products in the grid belong to at least one of the selected categories |
| UI-FLT-004 | Checking a parent category checks all its child categories | DT | Parent category has child categories | 1. Check the parent category | All child category checkboxes become checked |
| UI-FLT-005 | Unchecking all child categories unchecks the parent | DT | Parent and all its children are checked | 1. Uncheck each child category in turn | Parent category checkbox becomes unchecked |
| UI-FLT-006 | Unchecking some child categories keeps the parent unchecked | DT | Parent and all its children are checked | 1. Uncheck one child category | Parent is no longer shown as checked; the other children remain checked |
| UI-FLT-007 | Checking one brand shows only products of that brand | Functional | Home page | 1. Check one brand | All products in the grid belong to that brand |
| UI-FLT-008 | Checking multiple brands shows the union of selected brands | Functional | Home page | 1. Check two brands | Products in the grid belong to at least one of the selected brands |
| UI-FLT-009 | Category and brand selected together produce the intersection | Functional | Home page | 1. Check one category<br>2. Check one brand | Grid shows only products that belong to both the category and the brand |
| UI-FLT-010 | Empty state when category and brand intersection is empty | EP | A category and a brand exist with no common products | 1. Check both the category and the brand | Grid is empty; an empty-state message is shown [TBC: message wording] |
| UI-FLT-011 | Price slider default range is $1 to $100, maximum $200 | Functional | Home page | 1. Look at the price slider | Default minimum $1, default maximum $100; the slider's overall maximum is $200 |
| UI-FLT-012 | Dragging the slider shows only products within the range | Functional | Home page | 1. Drag the slider to a new range | All products in the grid have prices within the range (inclusive) |
| UI-FLT-013 | Lower bound $1 includes a product priced at $1 | BVA | A product priced at $1 exists | 1. Set the range to $1 to $100 | The $1 product is displayed in the grid |
| UI-FLT-014 | Upper bound $200 includes a product priced at $200 | BVA | A product priced at $200 exists | 1. Set the range to $1 to $200 | The $200 product is displayed in the grid [TBC: whether a $200 product exists in the catalog] |
| UI-FLT-015 | Sort dropdown contains four options | Functional | Home page | 1. Open the sort dropdown | Shows Name A-Z, Name Z-A, Price High-Low, Price Low-High |
| UI-FLT-016 | Selecting Name A-Z sorts by name ascending | Functional | Home page | 1. Select Name A-Z | Grid is sorted by name from A to Z |
| UI-FLT-017 | Selecting Name Z-A sorts by name descending | Functional | Home page | 1. Select Name Z-A | Grid is sorted by name from Z to A |
| UI-FLT-018 | Selecting Price Low-High sorts by price ascending | Functional | Home page | 1. Select Price Low-High | Grid is sorted by price from low to high |
| UI-FLT-019 | Selecting Price High-Low sorts by price descending | Functional | Home page | 1. Select Price High-Low | Grid is sorted by price from high to low |
| UI-FLT-020 | Sorting and filtering work together | Functional | Home page | 1. Check one category<br>2. Select Price Low-High | Grid shows only products in that category, sorted by price ascending |

## 4. Category Browse Page

| ID | Title | Technique | Precondition | Steps | Expected Result |
|---|---|---|---|---|---|
| UI-CAT-001 | Clicking a category name opens the category page | Functional | A category entry point exists on the home page or navigation | 1. Click a category name | Category page opens; the page title shows the category name |
| UI-CAT-002 | Category page shows the same filter controls as the home page | Functional | Category page is open | 1. Look at the page | Category checkboxes, brand checkboxes, sort dropdown, pagination, and price range slider are displayed |
| UI-CAT-003 | Category page grid contains only products of that category | Functional | A category page is open | 1. Look at the grid | All products belong to that category (including subcategories, if designed that way [TBC]) |
| UI-CAT-004 | Filters on the category page behave as on the home page | Functional | Category page is open | 1. Check one brand | Grid narrows further to products in that category and of that brand |

## 5. Product Detail Page

| ID | Title | Technique | Precondition | Steps | Expected Result |
|---|---|---|---|---|---|
| UI-DET-001 | Detail page shows complete information | Functional | Open any in-stock product's detail page | 1. Look at the page | Shows image, name, description, price, category badge, and brand badge |
| UI-DET-002 | Discounted product shows struck-through original price, discounted price, and discount percentage | Functional | Open a discounted product's detail page | 1. Look at the price area | Original price is struck through; discounted price and discount percentage badge are shown |
| UI-DET-003 | Default quantity is 1 for an in-stock product | Functional | Open an in-stock product's detail page | 1. Look at the quantity input | Quantity is 1 |
| UI-DET-004 | Clicking plus increases quantity by 1 | Functional | Quantity is 1 | 1. Click plus | Quantity becomes 2 |
| UI-DET-005 | Clicking minus decreases quantity by 1 | Functional | Quantity is 3 | 1. Click minus | Quantity becomes 2 |
| UI-DET-006 | Clicking minus at quantity 1 keeps it at 1 | BVA (lower bound) | Quantity is 1 | 1. Click minus | Quantity remains 1; no 0 or negative value appears |
| UI-DET-007 | Typing a valid quantity is accepted | EP | Open an in-stock product's detail page | 1. Type 5 in the input | Quantity shows 5 |
| UI-DET-008 | Typing 0 clamps quantity to 1 | BVA (below lower bound) | Open an in-stock product's detail page | 1. Type 0 | Quantity is corrected to 1 |
| UI-DET-009 | Typing 1 keeps quantity at 1 | BVA (lower bound) | Open an in-stock product's detail page | 1. Type 1 | Quantity is 1 |
| UI-DET-010 | Typing 999,999,999 keeps quantity unchanged | BVA (upper bound) | Open an in-stock product's detail page | 1. Type 999999999 | Quantity is 999999999 |
| UI-DET-011 | Typing 1,000,000,000 clamps quantity to 999,999,999 | BVA (above upper bound) | Open an in-stock product's detail page | 1. Type 1000000000 | Quantity is corrected to 999999999 |
| UI-DET-012 | Typing a negative number clamps quantity to 1 | BVA (below lower bound) | Open an in-stock product's detail page | 1. Type -1 | Quantity is corrected to 1 |
| UI-DET-013 | Behavior when non-numeric characters are typed | EP | Open an in-stock product's detail page | 1. Type abc | Input is rejected or quantity keeps its previous value [TBC: exact behavior] |
| UI-DET-014 | Add to cart shows success message | Functional | Open an in-stock product's detail page; quantity is 2 | 1. Click "Add to Cart" | Shows "Product added to shopping cart."; the cart contains this product with quantity 2 |
| UI-DET-015 | Add to Cart button is disabled for out-of-stock non-rental product | DT | Open the detail page of an out-of-stock, non-rental product | 1. Look at the "Add to Cart" button | Button is disabled |
| UI-DET-016 | Out-of-stock text is shown in red | Functional | Same as UI-DET-015 | 1. Look at the out-of-stock text | "Out of stock" is displayed in red |
| UI-DET-017 | Rental product shows a 1 to 10 hour duration slider | Functional | Open a rental product's detail page | 1. Look at the quantity control | A duration slider with values from 1 to 10 hours is shown; plus and minus buttons are not shown |
| UI-DET-018 | Rental duration slider lower bound is 1 hour | BVA (lower bound) | Open a rental product's detail page | 1. Drag the slider fully left | Duration is 1 hour; total = hourly rate × 1 |
| UI-DET-019 | Rental duration slider upper bound is 10 hours | BVA (upper bound) | Open a rental product's detail page | 1. Drag the slider fully right | Duration is 10 hours; total = hourly rate × 10 |
| UI-DET-020 | Rental total price changes with duration | Functional | Open a rental product's detail page | 1. Set duration to 3 hours | Total = hourly rate × 3 |
| UI-DET-021 | Logged-in user clicking favorite sees success message | Functional | Logged in; product is not in favorites | 1. Click "Add to Favorites" | Shows "Product added to your favorites list." |
| UI-DET-022 | Favoriting again shows already-in-favorites message | DT | Logged in; product is already in favorites | 1. Click "Add to Favorites" again | Shows "Product already in your favorites list." |
| UI-DET-023 | Not logged in clicking favorite shows unauthorized message | DT | Not logged in | 1. Click "Add to Favorites" | Shows "Unauthorized, can not add product to your favorite list." |
| UI-DET-024 | Detail page shows related products | Functional | Open a detail page that has related products | 1. Look at the bottom of the page | A related products section is shown; items in it can be clicked to open their detail pages |
| UI-DET-025 | No related products: related section shows no content | EP | Open a detail page with no related products | 1. Look at the bottom of the page | Related section is empty or not shown [TBC: empty-state behavior] |

## 6. Rental Product List Page

| ID | Title | Technique | Precondition | Steps | Expected Result |
|---|---|---|---|---|---|
| UI-RENT-001 | Rental page lists all rental products | Functional | Rental products exist in the system | 1. Open the rental products page | Every product in the list is a rental product |
| UI-RENT-002 | Rental product card shows image, name, and description | Functional | Rental page is loaded | 1. Look at any card | Card contains image, name, and description |
| UI-RENT-003 | Empty state when there are no rental products | EP | No rental products in the system (test environment) | 1. Open the rental products page | Empty-state message is shown [TBC: message wording] |
| UI-RENT-004 | Clicking a rental product opens detail page with duration slider | Functional | Rental page is loaded | 1. Click any rental product | Detail page shows the 1 to 10 hour duration slider |

## 7. Admin Product Management Page

| ID | Title | Technique | Precondition | Steps | Expected Result |
|---|---|---|---|---|---|
| UI-ADM-001 | Admin login redirects to the admin dashboard | Functional | Log in with an admin account | 1. Complete login | Redirects to `/admin/dashboard` |
| UI-ADM-002 | Regular user cannot access the admin product page | DT | Log in with a regular user account | 1. Directly access the admin product page URL | Product management content is not shown; user is redirected or shown a permission message [TBC: exact behavior] |
| UI-ADM-003 | Product management page lists products | Functional | Admin is logged in | 1. Open the product management page | Product list is shown, including columns such as name and price [TBC: exact columns] |
| UI-ADM-004 | Required field validation in the add product form | EP | Admin is logged in and in the add product form | 1. Leave name empty and submit | Form is not submitted; name field shows a required message [TBC: message wording] |
| UI-ADM-005 | Add product form rejects negative price | BVA (below lower bound) | Same as above | 1. Enter -1 as price and submit | Form is not submitted; a price validation message is shown [TBC] |
| UI-ADM-006 | Newly added product appears in the list after success | Functional | Same as above | 1. Enter valid information and submit | Success message is shown; the product appears in the list |
| UI-ADM-007 | Editing a product updates its information | Functional | An editable product exists | 1. Change the product name and save | Name is updated in the list; success message is shown |
| UI-ADM-008 | Deleting a product requires confirmation | DT | A deletable product exists | 1. Click delete<br>2. Cancel in the confirmation dialog | Product still exists |
| UI-ADM-009 | Product is removed from the list after confirming deletion | Functional | Same as above | 1. Click delete<br>2. Confirm | Product is removed from the list; success message is shown |
