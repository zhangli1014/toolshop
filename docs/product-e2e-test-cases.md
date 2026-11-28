# Test Cases – Product Module, E2E Layer

- **Application under test:** Practice Software Testing (frontend `{UI_BASE}`, backend API `https://api.practicesoftwaretesting.com`)
- **Scope:** Complete business flows across pages and modules, involving product browsing, shopping cart, checkout, invoices, favorites, login, and the admin dashboard
- **Out of scope:** Interaction details and boundary values of individual controls (covered by the UI layer); full coverage of calculation rules and API parameters (covered by the API layer)
- **Requirement source:** User stories v5 (Product Overview, Product Detail, Rental Products, Checkout, Favorites, Admin Dashboard)
- **Principle:** Keep only representative paths per flow to prove the whole flow works; each case verifies only the integration points specific to that flow
- **Convention:** Items marked [TBC] need to be confirmed in the actual environment first

---

## 1. Core Shopping Flow

| ID | Title | Precondition | Steps | Expected Result |
|---|---|---|---|---|
| E2E-SHOP-001 | Browse product, open detail, add to cart, and see it in the cart | Logged in as a regular user; cart is empty | 1. On the home page, click any in-stock product<br>2. Keep quantity at 1 on the detail page and click "Add to Cart"<br>3. Open the shopping cart page | Shows "Product added to shopping cart."; the cart contains the product with quantity 1; name and price match the detail page |
| E2E-SHOP-002 | Search for a product and add it to cart | Logged in; cart is empty | 1. Enter a keyword with matches in the search box and submit<br>2. Click the first result<br>3. Add to cart<br>4. Open the shopping cart page | Cart contains the searched product |
| E2E-SHOP-003 | Filter by category, open detail, and add to cart | Logged in; cart is empty | 1. Open a category page<br>2. Check a brand<br>3. Click the first product in the results<br>4. Set quantity to 2 and add to cart | Cart shows quantity 2 for the product; the product belongs to the selected category and brand |
| E2E-SHOP-004 | Out-of-stock product cannot be added to cart | Logged in; an out-of-stock, non-rental product exists | 1. Find the out-of-stock product and open its detail page<br>2. Try to click "Add to Cart" | Button is disabled; the cart does not contain the product |

## 2. Rental Flow

| ID | Title | Precondition | Steps | Expected Result |
|---|---|---|---|---|
| E2E-RENT-001 | Select rental product, set duration, and see rental marker at checkout | Logged in; cart is empty; a rental product exists | 1. Open the rental products page and click any product<br>2. Set duration to 3 hours and record the total<br>3. Add to cart<br>4. Open checkout | Checkout marks the product "This is a rental item"; product total = hourly rate × 3 |

## 3. Combination Discount Flow

| ID | Title | Precondition | Steps | Expected Result |
|---|---|---|---|---|
| E2E-DISC-001 | Combination discount applies when cart has both rental and non-rental products | Logged in; cart is empty; rental and non-rental products exist | 1. Add one non-rental product<br>2. Add one rental product<br>3. Open the cart and check the subtotal | Subtotal shows a 15% combination discount; discounted amount = original subtotal × 0.85 |
| E2E-DISC-002 | Combination discount is removed after all rental products are removed | Same as E2E-DISC-001; cart already has the combination discount | 1. Remove all rental products from the cart<br>2. Check the subtotal | Combination discount is no longer shown; subtotal equals the remaining non-rental amount |
| E2E-DISC-003 | Invoice shows the combination discount amount after checkout | Same as E2E-DISC-001; checkout completed | 1. Complete checkout<br>2. Open the generated invoice | Invoice shows the combination discount amount, matching the discount in the cart |

## 4. Location-Based Discount Flow

| ID | Title | Precondition | Steps | Expected Result |
|---|---|---|---|---|
| E2E-LOC-001 | Discount applies in cart when access location matches a supported city | A location-based discount product exists; browser location is simulated as one of the supported cities [TBC: simulation method and city-to-discount rates] | 1. Open the discounted product's detail page and record the discounted price<br>2. Add to cart<br>3. View the cart | The product price in the cart matches the discounted price on the detail page |
| E2E-LOC-002 | No discount when access location does not match | Same as above; simulated location is an unsupported city | 1. Open the discounted product's detail page<br>2. Add to cart<br>3. View the cart | No discount is shown; cart price is the original price |

## 5. Favorites Flow

| ID | Title | Precondition | Steps | Expected Result |
|---|---|---|---|---|
| E2E-FAV-001 | Unauthenticated favorite is rejected; can favorite after login | Not logged in; product is not in favorites | 1. Open product detail page and click "Add to Favorites"<br>2. Check the message<br>3. Log in<br>4. Return to the product detail page and click "Add to Favorites" again<br>5. Open the favorites list | Step 2 shows the unauthorized message; step 4 shows "Product added to your favorites list."; the favorites list contains the product |
| E2E-FAV-002 | Remove a product from the favorites list | Logged in; favorites list has a product | 1. Open the favorites list<br>2. Remove the product | List refreshes; the product no longer appears |

## 6. Admin and Storefront Integration

| ID | Title | Precondition | Steps | Expected Result |
|---|---|---|---|---|
| E2E-ADM-001 | Product added by admin can be found on the storefront | Admin is logged in | 1. Add a new product in the admin area and record its name<br>2. Log out of admin and search for that name on the storefront | Search results include the product; detail page information matches what was entered in admin |
| E2E-ADM-002 | Admin price change is reflected on the storefront detail page | Admin is logged in; an editable product exists | 1. In admin, change a product's price to a new value<br>2. Open that product's detail page on the storefront | Detail page shows the new price |
| E2E-ADM-003 | Product deleted by admin no longer appears on the storefront | Admin is logged in; a deletable product exists (not referenced by any cart) | 1. Delete the product in admin<br>2. Search for the product on the storefront | Search results do not include the product [TBC: frontend cache refresh timing] |
| E2E-ADM-004 | Deleting a product already in a cart is rejected or shows a warning | A product exists that has been added to a cart | 1. Try to delete that product in admin | Deletion is rejected or a referenced-product warning is shown [TBC: exact behavior; see API 409] |
