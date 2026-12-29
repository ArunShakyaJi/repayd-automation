# RYSE Product Module: Voucher and Product Creation 

The Create Product screen is where a hotel adds what it lists on its e-commerce website. This document covers the **Voucher** tab (sections 1 and 2) and the Product tab (sections 3 and 4). 

|Screen|Path on staging.ryse.today|Purpose|
|---|---|---|
|Products|/admin/screen/44/Products|List, search and archive items; Add<br>Product button|
|Create Product|/admin/screen/166/Create Product|Voucher and Product tabs|
|Voucher Details|/admin/screen/168/Voucher Details|Details, Policies and Voucher Template<br>tabs|
|Product Details|/admin/screen/124/Product Details|Detail and Policies tabs; shows the<br>product, its image and variants|



## 1. Single Price voucher 

A Single Price voucher has one price and no additional variants. 

1 / 66 

### 1.1 Flow 

A Single Price voucher is saved in one submit 



<!-- Start of picture text -->
Open Products and click Add Product<br>products__get fills the product list<br>Voucher form loads its options<br>product data, outlets, categories, sub categories<br>Fill the form with Product Type: Single Price<br>details, price, validity, description<br>no: error<br>Submit: is the SKU unique?<br>product-sku-validate<br>yes<br>Voucher is saved<br>add-voucher-config<br>Voucher Details opens with a success message<br>getproductdata, get-product-image<br>Add an image, review policies and template<br>on Voucher Details<br><!-- End of picture text -->

Single Price voucher flow 

### 1.2 Steps 

In every cURL, replace <mark>`<AUTH_TOKEN>` ,</mark> <mark>`<CLIENT_ID>`</mark> and <mark>`<COOKIES>`</mark> with values from your own session. 

#### **Step 1.** Open **Products** from the sidebar. 

```
curl --url 'https://staging.ryse.today/konect/v1/connectors/sync/products__get/' \
  -H 'accept: application/json' \
```

- <mark>`-H 'accept-language: en-US,en;q=0.9' \ -H 'authorization: Token <AUTH_TOKEN>' \ -H 'client: <CLIENT_ID>' \ -H 'content-type: application/json' \`</mark> 

- <mark>`-b '<COOKIES>' \`</mark> 

- <mark>`-H 'disable-log: true' \`</mark> 

- <mark>`-H 'organisation: 1193' \`</mark> 

- <mark>`-H 'origin: https://staging.ryse.today' \`</mark> 

- <mark>`-H 'priority: u=1, i' \ -H 'referer: https://staging.ryse.today/admin/screen/44/Products' \ -H 'sec-ch-ua: "Not=A?Brand";v="99", "Google Chrome";v="151", "Chromium";v="151"' \`</mark> 

2 / 66 

- <mark>`-H 'sec-ch-ua-mobile: ?0' \ -H 'sec-ch-ua-platform: "Linux"' \ -H 'sec-fetch-dest: empty' \ -H 'sec-fetch-mode: cors' \ -H 'sec-fetch-site: same-origin' \ -H 'user-agent: Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/151.0.0.0 Safari/537.36' \`</mark> `--data-raw '{"data":{"page_size":10,"page":1,"user_pk":1550}}'` 

**Step 2.** Click **Add Product** and stay on the **Voucher** tab. The form makes four calls. 

- `curl --url 'https://staging.ryse.today/konect/v1/connectors/sync/getproductdata/'` <mark>`\ -H 'accept: application/json' \ -H 'accept-language: en-US,en;q=0.9' \ -H 'authorization: Token <AUTH_TOKEN>' \ -H 'client: <CLIENT_ID>' \ -H 'content-type: application/json' \ -b '<COOKIES>' \ -H 'disable-log: true' \ -H 'organisation: 1193' \ -H 'origin: https://staging.ryse.today' \ -H 'priority: u=1, i' \ -H 'referer: https://staging.ryse.today/admin/screen/166/Create%20Product' \ -H 'sec-ch-ua: "Not=A?Brand";v="99", "Google Chrome";v="151", "Chromium";v="151"' \ -H 'sec-ch-ua-mobile: ?0' \ -H 'sec-ch-ua-platform: "Linux"' \ -H 'sec-fetch-dest: empty' \ -H 'sec-fetch-mode: cors' \`</mark> 

- <mark>`-H 'sec-fetch-site: same-origin' \`</mark> 

```
  -H 'user-agent: Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like
Gecko) Chrome/151.0.0.0 Safari/537.36' \
  --data-raw '{"data":{"user_pk":1550}}'
```

```
curl --url 'https://staging.ryse.today/api/v1/fetch-outlets/' \
  -H 'accept: application/json' \
  -H 'accept-language: en-US,en;q=0.9' \
  -H 'authorization: Token <AUTH_TOKEN>' \
```

- <mark>`-H 'client: <CLIENT_ID>' \`</mark> 

- <mark>`-H 'content-type: application/json' \ -b '<COOKIES>' \ -H 'disable-log: true' \ -H 'organisation: 1193' \`</mark> 

- <mark>`-H 'origin: https://staging.ryse.today' \`</mark> 

- <mark>`-H 'priority: u=1, i' \`</mark> 

- <mark>`-H 'referer: https://staging.ryse.today/admin/screen/166/Create%20Product' \ -H 'sec-ch-ua: "Not=A?Brand";v="99", "Google Chrome";v="151", "Chromium";v="151"' \ -H 'sec-ch-ua-mobile: ?0' \`</mark> 

- <mark>`-H 'sec-ch-ua-platform: "Linux"' \`</mark> 

3 / 66 

- <mark>`-H 'sec-fetch-dest: empty' \`</mark> 

- <mark>`-H 'sec-fetch-mode: cors' \`</mark> 

- <mark>`-H 'sec-fetch-site: same-origin' \`</mark> 

- <mark>`-H 'user-agent: Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/151.0.0.0 Safari/537.36' \ --data-raw`</mark> `'{"data":{"search":"","page_size":999,"page":1,"is_active":true},"signal":{}}'` 

```
curl --url 'https://staging.ryse.today/konect/v1/connectors/sync/Get-outletss-
categorys/' \
```

- <mark>`-H 'accept: application/json' \`</mark> 

- <mark>`-H 'accept-language: en-US,en;q=0.9' \`</mark> 

- <mark>`-H 'authorization: Token <AUTH_TOKEN>' \`</mark> 

- <mark>`-H 'client: <CLIENT_ID>' \`</mark> 

- <mark>`-H 'content-type: application/json' \`</mark> 

- <mark>`-b '<COOKIES>' \`</mark> 

- <mark>`-H 'disable-log: true' \`</mark> 

- <mark>`-H 'organisation: 1193' \`</mark> 

- <mark>`-H 'origin: https://staging.ryse.today' \`</mark> 

- <mark>`-H 'priority: u=1, i' \`</mark> 

- <mark>`-H 'referer: https://staging.ryse.today/admin/screen/166/Create%20Product' \ -H 'sec-ch-ua: "Not=A?Brand";v="99", "Google Chrome";v="151",`</mark> 

- <mark>`"Chromium";v="151"' \`</mark> 

- <mark>`-H 'sec-ch-ua-mobile: ?0' \`</mark> 

- <mark>`-H 'sec-ch-ua-platform: "Linux"' \`</mark> 

- <mark>`-H 'sec-fetch-dest: empty' \`</mark> 

- <mark>`-H 'sec-fetch-mode: cors' \`</mark> 

- <mark>`-H 'sec-fetch-site: same-origin' \`</mark> 

- <mark>`-H 'user-agent: Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/151.0.0.0 Safari/537.36' \`</mark> 

```
  --data-raw
'{"data":{"search":"","page_size":999,"page":1,"is_active":true},"signal":{}}'
```

```
curl --url 'https://staging.ryse.today/konect/v1/connectors/sync/get-sub-category-
product/' \
  -H 'accept: application/json' \
```

- <mark>`-H 'accept-language: en-US,en;q=0.9' \`</mark> 

- <mark>`-H 'authorization: Token <AUTH_TOKEN>' \`</mark> 

- <mark>`-H 'client: <CLIENT_ID>' \`</mark> 

- <mark>`-H 'content-type: application/json' \`</mark> 

- <mark>`-b '<COOKIES>' \`</mark> 

- <mark>`-H 'disable-log: true' \`</mark> 

- <mark>`-H 'organisation: 1193' \`</mark> 

- <mark>`-H 'origin: https://staging.ryse.today' \`</mark> 

- <mark>`-H 'priority: u=1, i' \`</mark> 

- <mark>`-H 'referer: https://staging.ryse.today/admin/screen/166/Create%20Product' \`</mark> 

- <mark>`-H 'sec-ch-ua: "Not=A?Brand";v="99", "Google Chrome";v="151",`</mark> 

- <mark>`"Chromium";v="151"' \`</mark> 

- <mark>`-H 'sec-ch-ua-mobile: ?0' \`</mark> 

4 / 66 

```
  -H 'sec-ch-ua-platform: "Linux"' \
```

```
  -H 'sec-fetch-dest: empty' \
```

```
  -H 'sec-fetch-mode: cors' \
```

```
  -H 'sec-fetch-site: same-origin' \
```

```
  -H 'user-agent: Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like
Gecko) Chrome/151.0.0.0 Safari/537.36' \
  --data-raw
'{"data":{"search":"","page_size":999,"page":1,"is_active":true,"id":[]},"signal":
{}}'
```

**Step 3.** Enter the **Name** and a unique **SKU** . 

**Step 4.** Set **Product Type** to **Single Price** . 

**Step 5.** Choose **Active** or **Inactive** for the website. 

**Step 6.** Optionally pick one **Label** . 

**Step 7.** Select one or more **Outlets** and **Categories** , then an optional **Sub Category** . Selecting a category reloads the sub categories. 

```
curl --url 'https://staging.ryse.today/konect/v1/connectors/sync/get-sub-category-
product/' \
```

```
  -H 'accept: application/json' \
```

```
  -H 'accept-language: en-US,en;q=0.9' \
```

```
  -H 'authorization: Token <AUTH_TOKEN>' \
```

```
  -H 'client: <CLIENT_ID>' \
```

```
  -H 'content-type: application/json' \
```

```
  -b '<COOKIES>' \
```

```
  -H 'disable-log: true' \
```

```
  -H 'organisation: 1193' \
```

```
  -H 'origin: https://staging.ryse.today' \
```

```
  -H 'priority: u=1, i' \
```

```
  -H 'referer: https://staging.ryse.today/admin/screen/166/Create%20Product' \
```

```
  -H 'sec-ch-ua: "Not=A?Brand";v="99", "Google Chrome";v="151",
```

```
"Chromium";v="151"' \
```

```
  -H 'sec-ch-ua-mobile: ?0' \
```

```
  -H 'sec-ch-ua-platform: "Linux"' \
```

```
  -H 'sec-fetch-dest: empty' \
```

```
  -H 'sec-fetch-mode: cors' \
```

```
  -H 'sec-fetch-site: same-origin' \
```

```
  -H 'user-agent: Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like
Gecko) Chrome/151.0.0.0 Safari/537.36' \
  --data-raw
'{"data":{"search":"","page_size":999,"page":1,"is_active":true,"id":[{"id":3164,"
name":"Open Value Vouchers","category_name":"Open Value
Vouchers","parent_id":3162,"path":"1/3162/3164","level":2,"is_active":true,"root_c
ategory_id":"3162","position":2,"product_count":9,"children_data":[],"include_in_m
enu":true,"pk":3164}]},"signal":{}}'
```

**Step 8.** Enter the **Price** . For a discount, turn on **Discount Price** and set the reduced price, From and To dates. 

**Step 9.** For a service voucher, set the **Service Charge** switch. 

5 / 66 

**Step 10.** Optionally set **Available for sale From** and **Until** . 

**Step 11.** Select the **Validity** option and fill in its fields. 

#### **Step 12.** Add the **URL slug** and the **Description** . 

**Step 13.** Click **Submit** . product-sku-validate checks the SKU, then add-voucher-config saves the voucher. A duplicate SKU shows “Product with this SKU already exists”. The cURL below is add-voucher-config for a sample voucher named Test; product-sku-validate has not been captured. 

```
curl --url 'https://staging.ryse.today/konect/v1/connectors/sync/add-voucher-
config/' \
```

- <mark>`-H 'accept: application/json' \`</mark> 

- <mark>`-H 'accept-language: en-US,en;q=0.9' \`</mark> 

- <mark>`-H 'authorization: Token <AUTH_TOKEN>' \`</mark> 

- <mark>`-H 'client: <CLIENT_ID>' \`</mark> 

- <mark>`-H 'content-type: application/json' \`</mark> 

- <mark>`-b '<COOKIES>' \`</mark> 

- <mark>`-H 'disable-log: true' \`</mark> 

- <mark>`-H 'organisation: 1193' \`</mark> 

- <mark>`-H 'origin: https://staging.ryse.today' \`</mark> 

- <mark>`-H 'priority: u=1, i' \`</mark> 

- <mark>`-H 'referer: https://staging.ryse.today/admin/screen/166/Create%20Product' \`</mark> 

- <mark>`-H 'sec-ch-ua: "Not=A?Brand";v="99", "Google Chrome";v="151",`</mark> 

- <mark>`"Chromium";v="151"' \`</mark> 

- <mark>`-H 'sec-ch-ua-mobile: ?0' \`</mark> 

- <mark>`-H 'sec-ch-ua-platform: "Linux"' \`</mark> 

- <mark>`-H 'sec-fetch-dest: empty' \`</mark> 

- <mark>`-H 'sec-fetch-mode: cors' \`</mark> 

- <mark>`-H 'sec-fetch-site: same-origin' \`</mark> 

```
  -H 'user-agent: Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like
Gecko) Chrome/151.0.0.0 Safari/537.36' \
  --data-raw '{"pk":"","name":"Test","sku":"aascxxd","item_type":"Single
Price","status":"Active","labels":"","show_on_homepage":false,"outlet":"[{\"pk\":9
48,\"category_name\":\"New Hotel Pen\"},{\"pk\":959,\"category_name\":\"NEEEEEEEEE
OOOO\"}]","category_name":"[{\"pk\":3163,\"name\":\"Spa and
Wellness\"},{\"pk\":3166,\"name\":\"Festive\"},{\"pk\":3167,\"name\":\"Accommodati
on\"}]","subcategory_name":"[]","stock_status":"In
Stock","price":10000,"special_price_toggle":false,"service_charge":true,"eligible_
properties_toggle":false,"eligible_properties_ids":"","voucher_type":"Digital","in
clusion_dates":null,"exclusion_dates":null,"expiry_type":"No End
Date","url_key":"","short_description":"<div>AAA</div>","is_virtual_delivery_avail
able":true,"type":"Voucher","special_price":null,"special_price_from":null,"specia
l_price_to":null,"eligible_properties":[],"expiry_variant":"","expiry_days":1,"exp
iry_start_date":null,"expiry_date":null,"eligible_properties_list":[],"organisatio
n_id":1193,"user_pk":1550}'
```

**Step 14.** _Voucher Created Successfully_ appears and Voucher Details opens. 

```
curl --url 'https://staging.ryse.today/konect/v1/connectors/sync/get-product-
image/' \
  -H 'accept: application/json' \
  -H 'accept-language: en-US,en;q=0.9' \
```

6 / 66 

- <mark>`-H 'authorization: Token <AUTH_TOKEN>' \`</mark> 

- <mark>`-H 'client: <CLIENT_ID>' \`</mark> 

- <mark>`-H 'content-type: application/json' \`</mark> 

- <mark>`-b '<COOKIES>' \`</mark> 

- <mark>`-H 'disable-log: true' \`</mark> 

- <mark>`-H 'organisation: 1193' \`</mark> 

- <mark>`-H 'origin: https://staging.ryse.today' \`</mark> 

- <mark>`-H 'priority: u=1, i' \`</mark> 

- <mark>`-H 'referer: https://staging.ryse.today/admin/screen/168/Voucher%20Details' \`</mark> 

- <mark>`-H 'sec-ch-ua: "Not=A?Brand";v="99", "Google Chrome";v="151",`</mark> 

- <mark>`"Chromium";v="151"' \`</mark> 

- <mark>`-H 'sec-ch-ua-mobile: ?0' \`</mark> 

- <mark>`-H 'sec-ch-ua-platform: "Linux"' \`</mark> 

- <mark>`-H 'sec-fetch-dest: empty' \`</mark> 

- <mark>`-H 'sec-fetch-mode: cors' \`</mark> 

- <mark>`-H 'sec-fetch-site: same-origin' \`</mark> 

- <mark>`-H 'user-agent: Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/151.0.0.0 Safari/537.36' \`</mark> 

```
  --data-raw '{"data":{"pk":"","name":"Bowl","sku":"bowl","item_type":"Single
Price","status":"Active","labels":"Summer
```

```
Special","show_on_homepage":false,"outlet":"[{\"pk\":948,\"category_name\":\"New
Hotel Pen\"},{\"pk\":959,\"category_name\":\"NEEEEEEEEE
```

```
OOOO\"}]","category_name":"[{\"pk\":3164,\"name\":\"Open Value
```

```
Vouchers\"}]","subcategory_name":"[]","stock_status":"In
```

```
Stock","price":5000,"special_price_toggle":false,"eligible_properties_toggle":fals
e,"eligible_properties_ids":"","voucher_type":"Digital","inclusion_dates":null,"ex
clusion_dates":null,"expiry_type":"No End
```

```
Date","url_key":"","short_description":"<div>Desc</div>","is_virtual_delivery_avai
lable":true,"type":"Voucher","special_price":null,"special_price_from":null,"speci
al_price_to":null,"service_charge":true,"eligible_properties":[],"expiry_variant":
"","expiry_days":1,"expiry_start_date":null,"expiry_date":null,"eligible_propertie
s_list":[],"organisation_id":1193,"message":"Success","page":1,"page_size":10,"use
r_pk":1550}}'
```

### 1.3 Form fields 

|Field|Required|Description and rules|
|---|---|---|
|Name|Yes|Any text. Shown on the product page and in search<br>results.|
|SKU|Yes|Must always be unique. A duplicate shows “Product<br>with this SKU already exists” on Submit.|
|Product Type|Yes|Single Price.|
|Display on E-commerce website|Yes|Active shows the voucher, Inactive hides it.|
|Labels|No|One only. Options seen: Best Seller, Trending, Most<br>Popular, Customer Favourite, Top Rated, New<br>Arrival, Offers & Promotions, Summer Special.|
|Outlet|Yes|One or more of the hotel’s outlets.|



7 / 66 

|Field|Required|Description and rules|
|---|---|---|
|Category|Yes|One or more. Decides the voucher kind and website<br>placement.|
|Sub Category|No|Depends on the selected categories.|
|Price|Yes|Any amount.|
|Discount Price (switch)|No|Turns on Discount Price, From and To, which are<br>then required.|
|Service Charge (switch)|No|Charge is added only when on.|
|Available for sale From / Until|No|Purchase window.|
|Validity|Yes|See 1.5.|
|Product URL Slug|No|Unique text for the website address, such as<br>discounted-spa-package.|
|Description|Yes|Rich text, saved as HTML.|
|Meta Title|No|Below the URL slug on Voucher Details.|



### 1.4 Categories, service charge and tax 

Categories seen: Spa and Wellness, Open Value Vouchers, Dining, Festive, Accommodation, and Events and Celebrations. Open Value Vouchers is **monetary** ; the others are **service** vouchers. 

|Rule|Service voucher|Open Value (monetary) voucher|
|---|---|---|
|Redemption|One time only|Multiple times|
|Service charge|Added when the switch is on|Never, even if the switch is on|
|Tax|Can apply|Never|



The charge and tax values are already configured. Open Value Vouchers can be selected together with service categories, and the Open Value rules then apply. 

### 1.5 Validity 

|Option|Extra fields|Meaning|
|---|---|---|
|No End Date|None|Never expires.|
|Fixed Date Range|Start Date, End Date|Cannot be redeemed after the end<br>date.|



8 / 66 

|Option|Extra fields|Meaning|
|---|---|---|
|From Date of Purchase|Validity Unit (Days, Months or|Expiry is counted from the purchase|
||Years), Validity Period|date.|



### 1.6 API calls 

All calls go to https://staging.ryse.today with these headers. 

|Header|Value|
|---|---|
|authorization|Token <AUTH_TOKEN>|
|client|<CLIENT_ID>|
|organisation|Organisation ID, for example 1193|
|content-type|application/json|
|disable-log|true|



|When|Endpoint|Purpose|
|---|---|---|
|Product list|/konect/v1/connectors/sync/products__get/|Paginated list|
|Form load|/konect/v1/connectors/sync/getproductdata/|Product data for the user|
|Form load|/api/v1/fetch-outlets/|Outlet options|
|Form load|/konect/v1/connectors/sync/Get-outletss-<br>categorys/|Category options|
|Form load and<br>category change|/konect/v1/connectors/sync/get-sub-category-<br>product/|Sub category options|
|Submit|product-sku-validate/|Checks only that the SKU<br>is unique|
|After the check|/konect/v1/connectors/sync/add-voucher-config/|Saves the voucher|
|Voucher Details|/konect/v1/connectors/sync/get-product-image/|Product image|



The complete cURL for each captured call is under its step in 1.2. 

### 1.7 Voucher data 

Example values are from the sample voucher Bowl. 

9 / 66 

|Key|Example|Meaning|
|---|---|---|
|pk|“”|Record ID|
|name, sku|Bowl, bowl|Name and SKU|
|type|Voucher|Voucher or Product|
|item_type|Single Price|Product Type|
|status|Active|Website visibility|
|labels|Summer Special|One label|
|show_on_homepage|false|Homepage flag|
|outlet|[{pk: 948}, {pk: 959}]|Outlets, sent as a JSON string|
|category_name|[{pk: 3164}]|Categories, sent as a JSON string|
|subcategory_name|[]|Sub categories, sent as a JSON string|
|stock_status|In Stock|Stock state|
|price|5000|Price|
|special_price_toggle|false|Discount switch|
|special_price, special_price_from,<br>special_price_to|null|Discount price and dates|
|service_charge|true|Switch value; no effect on monetary<br>vouchers|
|voucher_type|Digital|Delivery format|
|is_virtual_delivery_available|true|Virtual delivery flag|
|expiry_type|No End Date|Validity option|
|expiry_variant|“”|Validity unit|
|expiry_days|1|Validity period|
|expiry_start_date, expiry_date|null|Fixed range|
|inclusion_dates, exclusion_dates|null|Included or excluded dates|
|eligible_properties_toggle|false|Eligible properties switch|
|eligible_properties_ids,<br>eligible_properties,<br>eligible_properties_list|empty|Selected properties|



10 / 66 

|Key|Example|Meaning|
|---|---|---|
|url_key|“”|URL slug|
|short_description|<div>Desc</div>|Description as HTML|
|organisation_id, user_pk|1193, 1550|Organisation and user|
|message, page, page_size|Success, 1, 10|Response and paging values|



## 2. Voucher with variants 

A variant voucher offers several priced options. The parent voucher is created first, then each variant is added from Voucher Details. 

### 2.1 Flow 

##### Variants are added one by one after the voucher is saved 



<!-- Start of picture text -->
Fill the form: Multiple Price Options<br>no price on this form<br>Submit: check that the SKU is unique<br>product-sku-validate<br>Parent voucher is saved<br>add-voucher-config<br>Voucher Details shows the Variant section<br>get-variant<br>Click Add Variants and fill the panel<br>add-variant-data; option name, price, discount<br>Submit: variant is validated<br>edit_products_validation<br>add more<br>Variant is saved<br>update_new_sku<br>Success message and variant list reloads<br>get-variant<br><!-- End of picture text -->

variant voucher flow 

11 / 66 

### 2.2 Stage 1: create the parent voucher 

1. Open **Products** , click **Add Product** and stay on the **Voucher** tab. 

2. Enter the **Name** and a unique **SKU** . 

3. Set **Product Type** to **Multiple Price Options** . The form asks for no price. 

4. Choose website visibility and optionally one **Label** . 

5. Select the **Outlets** , **Categories** and optional **Sub Category** . 

6. Set the **Service Charge** switch for a service voucher. 

7. Optionally set the sale window. 

8. Select the **Validity** option and fill in its fields. 

9. Add the URL slug and **Description** . 

10. Click **Submit** . product-sku-validate checks the SKU and add-voucher-config saves the voucher. A duplicate SKU shows the same error as in 1.2 and nothing is saved. 

11. _Voucher Created Successfully_ appears. Voucher Details opens with the Voucher, Image and Variant sections. 

Field rules, categories, charge, tax and validity are the same as in 1.3 to 1.5, except for price. 

### 2.3 Stage 2: add each variant 

**Step 1.** In the **Variant** section, click **Add Variants** . The side panel opens. 

```
curl --url 'https://staging.ryse.today/api/v1/add-variant-data/' \
  -H 'accept: application/json' \
  -H 'accept-language: en-US,en;q=0.9' \
  -H 'authorization: Token <AUTH_TOKEN>' \
  -H 'client: <CLIENT_ID>' \
  -H 'content-type: application/json' \
  -b '<COOKIES>' \
  -H 'disable-log: true' \
  -H 'organisation: 1193' \
  -H 'origin: https://staging.ryse.today' \
  -H 'priority: u=1, i' \
  -H 'referer: https://staging.ryse.today/admin/screen/168/Voucher%20Details' \
  -H 'sec-ch-ua: "Not=A?Brand";v="99", "Google Chrome";v="151",
"Chromium";v="151"' \
  -H 'sec-ch-ua-mobile: ?0' \
  -H 'sec-ch-ua-platform: "Linux"' \
  -H 'sec-fetch-dest: empty' \
  -H 'sec-fetch-mode: cors' \
  -H 'sec-fetch-site: same-origin' \
  -H 'user-agent: Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like
Gecko) Chrome/151.0.0.0 Safari/537.36' \
  --data-raw '{"data":{"pk":"","name":"Varient one","sku":"varonedf-
","item_type":"Multiple Price
Options","status":"Active","labels":"","show_on_homepage":false,"outlet":"[{\"pk\"
:948,\"category_name\":\"New Hotel
Pen\"},{\"pk\":959,\"category_name\":\"NEEEEEEEEE
OOOO\"}]","category_name":"[{\"pk\":3165,\"name\":\"Dining\"},{\"pk\":3167,\"name\
":\"Accommodation\"}]","subcategory_name":"[]","stock_status":"In
Stock","service_charge":true,"eligible_properties_toggle":false,"eligible_properti
es_ids":"","voucher_type":"Digital","inclusion_dates":null,"exclusion_dates":null,
```

12 / 66 

```
"expiry_type":"No End
```

```
Date","url_key":"","short_description":"<div>Desc</div>","is_virtual_delivery_avai
lable":true,"type":"Voucher","price":null,"special_price_toggle":false,"special_pr
ice":null,"special_price_from":null,"special_price_to":null,"eligible_properties":
[],"expiry_variant":"","expiry_days":1,"expiry_start_date":null,"expiry_date":null
,"eligible_properties_list":[],"organisation_id":1193,"message":"Success","user_pk
":1550}}'
```

**Step 2.** Enter the **Option Name** , for example Varient 1. 

**Step 3.** Enter the **Price** , for example 10,000. 

**Step 4.** If needed, turn on **Discount Price** and fill in the discount details. 

**Step 5.** Click **Submit** , or **Cancel** to close without saving. 

**Step 6.** edit_products_validation runs (cURL not captured), then update_new_sku saves the variant. 

- `curl --url 'https://staging.ryse.today/konect/v1/connectors/sync/update_new_sku/'` <mark>`\ -H 'accept: application/json' \ -H 'accept-language: en-US,en;q=0.9' \ -H 'authorization: Token <AUTH_TOKEN>' \ -H 'client: <CLIENT_ID>' \ -H 'content-type: application/json' \ -b '<COOKIES>' \ -H 'disable-log: true' \ -H 'organisation: 1193' \`</mark> 

- <mark>`-H 'origin: https://staging.ryse.today' \`</mark> 

- <mark>`-H 'priority: u=1, i' \`</mark> 

- <mark>`-H 'referer: https://staging.ryse.today/admin/screen/168/Voucher%20Details' \`</mark> 

- <mark>`-H 'sec-ch-ua: "Not=A?Brand";v="99", "Google Chrome";v="151", "Chromium";v="151"' \ -H 'sec-ch-ua-mobile: ?0' \`</mark> 

- <mark>`-H 'sec-ch-ua-platform: "Linux"' \`</mark> 

- <mark>`-H 'sec-fetch-dest: empty' \ -H 'sec-fetch-mode: cors' \`</mark> 

- <mark>`-H 'sec-fetch-site: same-origin' \`</mark> 

```
  -H 'user-agent: Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like
Gecko) Chrome/151.0.0.0 Safari/537.36' \
  --data-raw '{"pk":"","options_name":"Varient 1","sku":"varonedf-
","price":10000,"special_price_toggle":false,"voucher_type":"Voucher","quantity":n
ull,"special_price":null,"special_price_from":null,"special_price_to":null,"organi
sation_id":1193,"user_pk":1550}'
```

**Step 7.** _Variant created successfully_ appears and get-variant reloads the data. 

**Step 8.** Repeat from step 1 for the next variant. 

|Panel field|Required|Description|
|---|---|---|
|Option Name|Yes|Name of this option|



13 / 66 

|Panel field|Required|Description|
|---|---|---|
|Price|Yes|Price of this option|
|Discount Price (switch)|No|Enables a discounted price and its dates|



### 2.4 API calls 

The list and form-load calls and the headers are the same as in 1.6. 

|When|Endpoint|Purpose|
|---|---|---|
|Submit voucher|product-sku-validate/|SKU uniqueness check|
|After the check|/konect/v1/connectors/sync/add-voucher-<br>config/|Saves the parent voucher|
|Voucher Details|get-variant/|Loads variants|
|Panel opens|/api/v1/add-variant-data/|Sends the parent voucher data|
|Submit variant|edit_products_validation/|Validates the variant|
|After validation|/konect/v1/connectors/sync/update_new_<br>sku/|Saves the variant|



The complete cURL for each captured call is under its step in 2.3. 

### 2.5 Variant data 

|Key|Example|Meaning|
|---|---|---|
|pk|“”|Variant record ID, empty when new|
|options_name|Varient 1|Option Name|
|sku|varonedf-|SKU sent; the parent SKU in this sample. The<br>variant’s own SKU is in 2.6|
|price|10000|Variant price|
|special_price_toggle|false|Discount switch|
|special_price,<br>special_price_from,<br>special_price_to|null|Discount price and dates|
|voucher_type|Voucher|Intentionally Voucher in this call|
|quantity|null|Quantity|
|organisation_id, user_pk|1193, 1550|Organisation and user|



14 / 66 

### 2.6 Variant SKUs 

Every variant has its own SKU, which appears to be generated from its Option Name: OPTION A1 became option-a1. The sample response below lists the variants of one parent, and parent_sku links each variant to it. 

```
{
  "results": [
    {
      "sku": "option-a1",
      "name": "NEW VARIABLE PRODUCT TEST",
      "variant_name": "OPTION A1",
      "images": [],
      "stock_qty": 12,
      "stock_status": "In Stock",
      "value": "GBP 122.00",
      "parent_sku": "new-variable-product-test"
    },
    {
      "sku": "option-a2",
      "name": "NEW VARIABLE PRODUCT TEST",
      "variant_name": "OPTION A2",
      "images": [],
      "stock_qty": 21,
      "stock_status": "In Stock",
      "value": "GBP 123.00",
      "parent_sku": "new-variable-product-test"
    },
    {
      "sku": "option-3",
      "name": "NEW VARIABLE PRODUCT TEST",
      "variant_name": "Option 3",
      "images": [],
      "stock_qty": 122,
      "stock_status": "In Stock",
      "value": "GBP 1,212.00",
      "parent_sku": "new-variable-product-test"
    },
    {
      "sku": "option-31",
      "name": "NEW VARIABLE PRODUCT TEST",
      "variant_name": "Option 31",
      "images": [],
      "stock_qty": 122,
      "stock_status": "In Stock",
      "value": "GBP 1,212.00",
      "parent_sku": "new-variable-product-test"
    }
  ]
}
```

15 / 66 

|Key|Example|Meaning|
|---|---|---|
|sku|option-a1|SKU of the variant|
|name|NEW VARIABLE PRODUCT TEST|Name of the parent|
|variant_name|OPTION A1|Option Name|
|images|[]|Variant images|
|stock_qty|12|Quantity in stock|
|stock_status|In Stock|Stock state|
|value|GBP 122.00|Price with currency, sent as text|
|parent_sku|new-variable-product-test|SKU of the parent|



## 3. Single Price product 

A product is created on the **Product** tab of Create Product. It works mostly like a Single Price voucher, but it has a stock quantity and no voucher validity. A saved product is shown on Product Details (/admin/screen/124/Product Details). 

### 3.1 Flow 

#### A product is created from the Product tab 



<!-- Start of picture text -->
Fill the Product tab: Single Price<br>details, price, quantity, description<br>Submit: the SKU must be unique<br>product-sku-validate<br>Product is saved<br>add-voucher-config<br>Product Details shows the saved product<br>getproductdata, get-product-image, get-variant<br><!-- End of picture text -->

Single Price product flow 

### 3.2 Steps 

**Step 1.** Open **Products** from the sidebar and click **Add Product** . 

**Step 2.** Switch to the **Product** tab. The address changes to Create Product?componentTab=1 and the four form-load calls from step 2 in 1.2 run again. 

16 / 66 

**Step 3.** Enter the **Name** and a unique **SKU** . 

**Step 4.** Set **Product Type** to **Single Price** . 

**Step 5.** Choose **Active** or **Inactive** for the website, and optionally one **Label** . Active is selected by default. **Step 6.** Select one or more **Outlets** and **Categories** , then an optional **Sub Category** . Selecting a category reloads the sub categories, as in step 7 in 1.2. 

**Step 7.** Check the **Stock Status** , which is already set to In Stock, then enter the **Stock Quantity** and the **Price** . 

**Step 8.** If needed, turn on **Discount Price** and enter the reduced price and its dates. 

**Step 9.** Set the **Service Charge** switch, and optionally **Available for sale From** and **Until** . 

**Step 10.** Add the **Product URL Slug** if needed, and the **Description** . 

**Step 11.** Click **Submit** . product-sku-validate checks the SKU, then add-voucher-config saves the product. A duplicate SKU is rejected. 

```
curl --url 'https://staging.ryse.today/konect/v1/connectors/sync/add-voucher-
config/' \
```

```
  -H 'accept: application/json' \
```

```
  -H 'accept-language: en-US,en;q=0.9' \
```

```
  -H 'authorization: Token <AUTH_TOKEN>' \
```

```
  -H 'client: <CLIENT_ID>' \
```

```
  -H 'content-type: application/json' \
```

```
  -b '<COOKIES>' \
```

```
  -H 'disable-log: true' \
```

```
  -H 'organisation: 1193' \
```

```
  -H 'origin: https://staging.ryse.today' \
```

```
  -H 'priority: u=1, i' \
```

```
  -H 'referer:
```

```
https://staging.ryse.today/admin/screen/166/Create%20Product?componentTab=1' \
```

```
  -H 'sec-ch-ua: "Not=A?Brand";v="99", "Google Chrome";v="151",
"Chromium";v="151"' \
```

```
  -H 'sec-ch-ua-mobile: ?0' \
```

```
  -H 'sec-ch-ua-platform: "Linux"' \
```

```
  -H 'sec-fetch-dest: empty' \
```

```
  -H 'sec-fetch-mode: cors' \
```

```
  -H 'sec-fetch-site: same-origin' \
```

```
  -H 'user-agent: Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like
Gecko) Chrome/151.0.0.0 Safari/537.36' \
```

```
  --data-raw '{"pk":"","name":"Produuct","sku":"productt","item_type":"Single
Price","status":"Active","show_on_homepage":false,"labels":"","outlet":"[{\"pk\":9
48,\"category_name\":\"New Hotel Pen\"},{\"pk\":959,\"category_name\":\"NEEEEEEEEE
OOOO\"}]","category_name":"[{\"pk\":3164,\"name\":\"Open Value
```

```
Vouchers\"},{\"pk\":3166,\"name\":\"Festive\"}]","subcategory_name":"[]","stock_st
atus":"In
```

```
Stock","quantity":10000,"price":5000,"special_price_toggle":false,"service_charge"
:false,"inclusion_dates":null,"exclusion_dates":null,"eligible_properties_toggle":
false,"eligible_properties_ids":"0","url_key":"","short_description":"<div>Done</d
iv>","type":"Product","is_virtual_delivery_available":false,"special_price":null,"
```

17 / 66 

```
special_price_from":null,"special_price_to":null,"eligible_properties":[],"eligibl
e_properties_list":[],"organisation_id":1193,"user_pk":1550}'
```

**Step 12.** The saved product opens on screen 124. Product Details loads the data, image and variants. 

|`curl`|`--url 'https://staging.ryse.today/konect/v1/connectors/sync/getproductdata/'`|
|---|---|
|`\`||
|`-H`<br>|`'accept: application/json' \`<br>|
|`-H`|`'accept-language: en-US,en;q=0.9' \`|
|`-H`|`'authorization: Token <AUTH_TOKEN>' \`|
|`-H`|`'client: <CLIENT_ID>' \`|
|`-H`|`'content-type: application/json' \`|
|`-b`|`'<COOKIES>' \`|
|`-H`|`'disable-log: true' \`|
|`-H`|`'organisation: 1193' \`|
|`-H`|`'origin: https://staging.ryse.today' \`|
|`-H`|`'priority: u=1, i' \`|
|`-H`<br>`-H`|`'referer: https://staging.ryse.today/admin/screen/124/Product%20Details' \`<br>`'sec-ch-ua: "Not=A?Brand";v="99", "Google Chrome";v="151",`|
|`"Chro`|`mium";v="151"' \`|
|`-H`|`'sec-ch-ua-mobile: ?0' \`|
|`-H`|`'sec-ch-ua-platform: "Linux"' \`|
|`-H`|`'sec-fetch-dest: empty' \`|
|`-H`|`'sec-fetch-mode: cors' \`|
|`-H`|`'sec-fetch-site: same-origin' \`|
|`-H`|`'user-agent: Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like`|
|`Gecko`<br>`--d`|`) Chrome/151.0.0.0 Safari/537.36' \`<br>`ata-raw`|
|`'{"da`|`ta":{"pk":4482,"name":"Produuct","sku":"productt","item_type":"Single`|
|`Price`|`","status":"Active","show_on_homepage":false,"labels":"","outlet":"[{\"pk\":9`|
|`48,\"`<br>`OOOO\`|`category_name\":\"New Hotel Pen\"},{\"pk\":959,\"category_name\":\"NEEEEEEEEE`<br>`"}]","category_name":"[{\"pk\":3164,\"name\":\"Open Value`|
|`Vouch`<br>`atus"`|`ers\"},{\"pk\":3166,\"name\":\"Festive\"}]","subcategory_name":"[]","stock_st`<br>`:"In`|



```
Stock","quantity":10000,"price":5000,"special_price_toggle":false,"service_charge"
:false,"inclusion_dates":null,"exclusion_dates":null,"eligible_properties_toggle":
false,"eligible_properties_ids":"0","url_key":"","short_description":"<div>Done</d
iv>","type":"Product","is_virtual_delivery_available":false,"special_price":null,"
special_price_from":null,"special_price_to":null,"eligible_properties":[],"eligibl
e_properties_list":[],"organisation_id":1193,"user_pk":1550}}'
```

```
curl --url 'https://staging.ryse.today/konect/v1/connectors/sync/get-product-
image/' \
  -H 'accept: application/json' \
  -H 'accept-language: en-US,en;q=0.9' \
  -H 'authorization: Token <AUTH_TOKEN>' \
  -H 'client: <CLIENT_ID>' \
  -H 'content-type: application/json' \
```

- <mark>`-b '<COOKIES>' \`</mark> 

- <mark>`-H 'disable-log: true' \`</mark> 

- <mark>`-H 'organisation: 1193' \`</mark> 

18 / 66 

```
  -H 'origin: https://staging.ryse.today' \
```

```
  -H 'priority: u=1, i' \
```

- <mark>`-H 'referer: https://staging.ryse.today/admin/screen/124/Product%20Details' \`</mark> 

- <mark>`-H 'sec-ch-ua: "Not=A?Brand";v="99", "Google Chrome";v="151",`</mark> 

```
"Chromium";v="151"' \
```

```
  -H 'sec-ch-ua-mobile: ?0' \
```

```
  -H 'sec-ch-ua-platform: "Linux"' \
```

```
  -H 'sec-fetch-dest: empty' \
```

```
  -H 'sec-fetch-mode: cors' \
```

```
  -H 'sec-fetch-site: same-origin' \
```

```
  -H 'user-agent: Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like
Gecko) Chrome/151.0.0.0 Safari/537.36' \
```

```
  --data-raw
```

```
'{"data":{"pk":4482,"name":"Produuct","sku":"productt","item_type":"Single
Price","status":"Active","show_on_homepage":false,"labels":"","outlet":"[{\"pk\":9
48,\"category_name\":\"New Hotel Pen\"},{\"pk\":959,\"category_name\":\"NEEEEEEEEE
OOOO\"}]","category_name":"[{\"pk\":3164,\"name\":\"Open Value
Vouchers\"},{\"pk\":3166,\"name\":\"Festive\"}]","subcategory_name":"[]","stock_st
atus":"In
```

```
Stock","quantity":10000,"price":5000,"special_price_toggle":false,"service_charge"
:false,"inclusion_dates":null,"exclusion_dates":null,"eligible_properties_toggle":
false,"eligible_properties_ids":"0","url_key":"","short_description":"<div>Done</d
iv>","type":"Product","is_virtual_delivery_available":false,"special_price":null,"
special_price_from":null,"special_price_to":null,"eligible_properties":[],"eligibl
e_properties_list":[],"organisation_id":1193,"page":1,"page_size":10,"user_pk":155
0}}'
```

```
curl --url 'https://staging.ryse.today/konect/v1/connectors/sync/get-variant/' \
  -H 'accept: application/json' \
```

```
  -H 'accept-language: en-US,en;q=0.9' \
```

- <mark>`-H 'authorization: Token <AUTH_TOKEN>' \`</mark> 

- <mark>`-H 'client: <CLIENT_ID>' \`</mark> 

- <mark>`-H 'content-type: application/json' \`</mark> 

- <mark>`-b '<COOKIES>' \`</mark> 

- <mark>`-H 'disable-log: true' \`</mark> 

- <mark>`-H 'organisation: 1193' \`</mark> 

- <mark>`-H 'origin: https://staging.ryse.today' \`</mark> 

- <mark>`-H 'priority: u=1, i' \`</mark> 

- <mark>`-H 'referer: https://staging.ryse.today/admin/screen/124/Product%20Details' \`</mark> 

- <mark>`-H 'sec-ch-ua: "Not=A?Brand";v="99", "Google Chrome";v="151",`</mark> 

- <mark>`"Chromium";v="151"' \`</mark> 

- <mark>`-H 'sec-ch-ua-mobile: ?0' \`</mark> 

- <mark>`-H 'sec-ch-ua-platform: "Linux"' \`</mark> 

- <mark>`-H 'sec-fetch-dest: empty' \`</mark> 

- <mark>`-H 'sec-fetch-mode: cors' \`</mark> 

- <mark>`-H 'sec-fetch-site: same-origin' \`</mark> 

- <mark>`-H 'user-agent: Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/151.0.0.0 Safari/537.36' \`</mark> 

```
  --data-raw
```

```
'{"data":{"pk":4482,"name":"Produuct","sku":"productt","item_type":"Single
Price","status":"Active","show_on_homepage":false,"labels":"","outlet":"[{\"pk\":9
48,\"category_name\":\"New Hotel Pen\"},{\"pk\":959,\"category_name\":\"NEEEEEEEEE
```

19 / 66 

```
OOOO\"}]","category_name":"[{\"pk\":3164,\"name\":\"Open Value
Vouchers\"},{\"pk\":3166,\"name\":\"Festive\"}]","subcategory_name":"[]","stock_st
atus":"In
```

```
Stock","quantity":10000,"price":5000,"special_price_toggle":false,"service_charge"
:false,"inclusion_dates":null,"exclusion_dates":null,"eligible_properties_toggle":
false,"eligible_properties_ids":"0","url_key":"","short_description":"<div>Done</d
iv>","type":"Product","is_virtual_delivery_available":false,"special_price":null,"
special_price_from":null,"special_price_to":null,"eligible_properties":[],"eligibl
e_properties_list":[],"organisation_id":1193,"page":1,"page_size":10,"user_pk":155
0}}'
```

### 3.3 Form fields 

|Field|Required|Description and rules|
|---|---|---|
|Name|Yes|Visible on the product page and in search engine<br>results.|
|SKU|Yes|Must always be unique.|
|Product Type|Yes|Single Price here. For Multiple Price Options, see<br>section 4.|
|Display on E-commerce website|Yes|Active shows the product, Inactive hides it. Active by<br>default.|
|Labels|No|Label visible on the website.|
|Outlet|Yes|One or more of the hotel’s outlets.|
|Category|Yes|One or more. Decides where the product is placed<br>on the website and how guests filter it.|
|Sub Category|No|Depends on the selected categories.|
|Stock Status|No|In Stock by default.|
|Stock Quantity|Yes|Available inventory.|
|Price|Yes|Shown with a $ sign on the form.|
|Discount Price (switch)|No|Turns on the discounted price and its dates. Off by<br>default.|
|Service Charge (switch)|No|Applies the pre-defined charges to the product. Off<br>by default.|
|Available for sale From / Until|No|First and last dates the product can be purchased.|
|Product URL Slug|No|Unique text for the website address, such as<br>discounted-spa-package.|



20 / 66 

|Field|Required|Description and rules|
|---|---|---|
|Description|Yes|Rich text, saved as HTML. The form states a|
|||maximum of 100 characters.|



### 3.4 API calls 

Headers, list and form-load calls are the same as in 1.6. The form-load calls run again when the Product tab opens. 

|When|Endpoint|Purpose|
|---|---|---|
|Submit|product-sku-validate/|SKU uniqueness check|
|After the check|/konect/v1/connectors/sync/add-voucher-config/|Saves the product, using the<br>same endpoint as vouchers|
|Product Details|/konect/v1/connectors/sync/getproductdata/|Product data|
|Product Details|/konect/v1/connectors/sync/get-product-image/|Product image|
|Product Details|/konect/v1/connectors/sync/get-variant/|Variants|



The complete cURLs are under steps 11 and 12 in 3.2. 

### 3.5 How product data differs from voucher data 

|Key|Product|Voucher|
|---|---|---|
|type|Product|Voucher|
|quantity|10000|Not sent|
|voucher_type|Not sent|Digital|
|expiry_type and other expiry fields|Not sent|Sent|
|is_virtual_delivery_available|false|true|
|eligible_properties_ids|“0”|“”|



Both columns come from add-voucher-config requests. The other keys have the meanings listed in 1.7. 

## 4. Product with variants 

A variant product offers several priced options, each with its own stock. The parent product is created first, then each variant is added from Product Details, as for a variant voucher in section 2. 

21 / 66 

### 4.1 Flow 

##### Variants are added one by one after the product is saved 



<!-- Start of picture text -->
Fill the form: Multiple Price Options<br>no price or quantity on this form<br>Submit: check that the SKU is unique<br>product-sku-validate<br>Product is saved<br>add-voucher-config<br>Product Details shows the Variant section<br>get-variant<br>Click Add Variants and fill the panel<br>add-variant-data; option name, price, quantity, discount<br>Submit: variant is validated<br>edit_products_validation<br>add more<br>Variant is saved<br>update_new_sku<br>Success message and variant list reloads<br>get-variant<br><!-- End of picture text -->

Product with variants flow 

### 4.2 Stage 1: create the parent product 

1. Open **Products** , click **Add Product** and switch to the **Product** tab. 

2. Enter the **Name** and a unique **SKU** . 

3. Set **Product Type** to **Multiple Price Options** . The form then has no Price, Discount Price or Stock Quantity. 

4. Choose website visibility and optionally one **Label** . 

5. Select the **Outlets** , **Categories** and optional **Sub Category** . 

6. Check the **Stock Status** , which is already set to In Stock. 

7. Set the **Service Charge** switch, and optionally the sale window. 

8. Add the URL slug if needed, and the **Description** . 

9. Click **Submit** . product-sku-validate checks the SKU and add-voucher-config saves the product. 

10. _Product Created Successfully_ appears. Product Details opens with the Product, Image and Variant sections. 

22 / 66 

Field rules are the same as in 3.3, except for price, discount and quantity, which are set on each variant. 

### 4.3 Stage 2: add each variant 

**Step 1.** In the **Variant** section, click **Add Variants** . add-variant-data runs and the side panel opens. 

**Step 2.** Enter the **Option Name** , for example Product 1. 

**Step 3.** Enter the **Price** , for example 10,000. 

**Step 4.** Enter the **Stock Quantity** , for example 1000. 

**Step 5.** If needed, turn on **Discount Price** and fill in the discount details. 

**Step 6.** Click **Submit** , or **Cancel** to close without saving. 

**Step 7.** edit_products_validation runs, then update_new_sku saves the variant. 

**Step 8.** _Variant created successfully_ appears and get-variant reloads the list. The variant is listed with its image, name, SKU and Variant Name. 

**Step 9.** Repeat from step 1 for the next variant. 

|Panel field|Required|Description|
|---|---|---|
|Option Name|Yes|Name of this option|
|Price|Yes|Price of this option|
|Stock Quantity|Yes|Stock of this option|
|Discount Price (switch)|No|Enables a discounted price and its dates. Off by<br>default|



The panel has no SKU field. In the recorded sample the parent SKU is mvdjbcshdc, and the SKU of variant Product 1 starts with product-1. See 2.6. 

### 4.4 API calls 

The list and form-load calls and the headers are the same as in 1.6. The cURLs for this flow have not been captured; 3.2 and 2.3 have the cURLs of the same endpoints for a Single Price product and a voucher variant. 

|When|Endpoint|Purpose|
|---|---|---|
|Submit product|product-sku-validate/|SKU uniqueness check|
|After the check|/konect/v1/connectors/sync/add-voucher-config/|Saves the parent product|
|Product Details|/konect/v1/connectors/sync/getproductdata/|Product data|
|Product Details|/konect/v1/connectors/sync/get-product-image/|Product image|



23 / 66 

|When|Endpoint|Purpose|
|---|---|---|
|Product Details|/konect/v1/connectors/sync/get-variant/|Loads variants|
|Product Details|fetch-shipment|Purpose to be confirmed|
|Panel opens|/api/v1/add-variant-data/|Sends the parent data|
|Submit variant|edit_products_validation/|Validates the variant|
|After validation|/konect/v1/connectors/sync/update_new_sku/|Saves the variant|
|Variant saved|/konect/v1/connectors/sync/get-variant/|Reloads the variants|



Product Details also reloads the outlet, category and sub category options. After a variant is saved, the product data, image and shipment calls run again too. 

### 4.5 How product variants differ from voucher variants 

|Item|Product variant|Voucher variant|
|---|---|---|
|Parent created on|Product tab|Voucher tab|
|Variants added from|Product Details (screen 124)|Voucher Details (screen 168)|
|Stock Quantity|Required for each variant|Not on the panel|
|Validity|None|Set on the parent voucher|



Both use the same panel calls. The keys sent to update_new_sku are listed in 2.5. 

## Open points 

- Requests for product-sku-validate and edit_products_validation are not yet captured, nor are the cURLs for section 4 or API responses other than the variant list in 2.6. 

- What is the exact rule for a generated variant SKU? It follows the Option Name, but the full value was cut off in the recording. 

- What does fetch-shipment load on Product Details? 

- Which endpoint returns the variant list in 2.6? 

- Is the URL slug generated automatically? It was blank during creation and showed _bowl_ afterwards. 

- Policies and Voucher Template are still to be documented. 

- Should a product be able to use the Open Value Vouchers category? The sample product does. 

- Which currency applies? The product form and the variant panel show $, but the variant list returns GBP. 

- Which keys store Available for sale From and Until? Both fields were empty in the samples. 

24 / 66 

Order Flow - with card 

curl --url 'https://staging.ryse.today/api/v1/get-property-details-and-extra/' \ 

-H 'accept: application/json' \ 

-H 'accept-language: en-US,en;q=0.9' \ 

-H 'authorization: Token 

eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjoxNTUwLCJjbGllbnRfdHlwZSI6InB1YmxpYyIsImV4c GlyeV90aW1lIjoiMjAyNi0xMi0yNCAwOTo0Mjo0OC40NjU3NDIrMDA6MDAiLCJqdGkiOiJKOVFIYU1nUWs2 U29nT2RETzE4bGFHOE14N2QzUmkifQ.igBvkevPFLqrX6cxpgNH6uAbTL0TIvRL9Lhr9Ytfks4' \ 

-H 'client: mC7u212kTMnjlqfVep4wXLN5mzg6M0bOimuMF1aP' \ 

-H 'content-type: application/json' \ 

-b 'private_content_version=b8237f2effac6044ec7631d61f058d7e; refreshToken=UVFDVUJBSkw3U28xVlhhbFBqVmZHdmIzb0dkMVlC; bearerToken=SjlRSGFNZ1FrNlNvZ09kRE8xOGxhRzhNeDdkM1Jp; initial_domain=c3RhZ2luZy5yeXNlLnRvZGF5; 

jwt_token=ZXlKaGJHY2lPaUpJVXpJMU5pSXNJblI1Y0NJNklrcFhWQ0o5LmV5SjFjMlZ5WDJsa0lqb3hOVFV3 TENKamJHbGxiblJmZEhsd1pTSTZJbkIxWW14cFl5SXNJbVY0Y0dseWVWOTBhVzFsSWpvaU1qQXlOaTB4T WkweU5DQXdPVG8wTWpvME9DNDBOalUzTkRJck1EQTZNREFpTENKcWRHa2lPaUpLT1ZGSVlVMW5VV3 MyVTI5blQyUkVUekU0YkdGSE9FMTROMlF6VW1raWZRLmlnQnZrZXZQRkxxclg2Y3hwZ05INnVBYlRMMFR JdlJMOUxocjlZdGZrczQ=' \ 

-H 'disable-log: true' \ 

-H 'organisation: 1193' \ 

-H 'origin: https://staging.ryse.today' \ 

-H 'priority: u=1, i' \ 

-H 'referer: https://staging.ryse.today/admin/screen/187/Orders' \ 

-H 'sec-ch-ua: "Not=A?Brand";v="99", "Google Chrome";v="151", "Chromium";v="151"' \ 

-H 'sec-ch-ua-mobile: ?0' \ 

-H 'sec-ch-ua-platform: "Linux"' \ 

-H 'sec-fetch-dest: empty' \ 

-H 'sec-fetch-mode: cors' \ 

-H 'sec-fetch-site: same-origin' \ 

25 / 66 

-H 'user-agent: Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/151.0.0.0 Safari/537.36' \ 

--data-raw '{"data":{"page":1,"page_size":10,"user_pk":1550}}' 

curl --url 'https://staging.ryse.today/konect/v1/connectors/sync/get_toggle/' \ 

-H 'accept: application/json' \ 

-H 'accept-language: en-US,en;q=0.9' \ 

-H 'authorization: Token 

eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjoxNTUwLCJjbGllbnRfdHlwZSI6InB1YmxpYyIsImV4c GlyeV90aW1lIjoiMjAyNi0xMi0yNCAwOTo0Mjo0OC40NjU3NDIrMDA6MDAiLCJqdGkiOiJKOVFIYU1nUWs2 U29nT2RETzE4bGFHOE14N2QzUmkifQ.igBvkevPFLqrX6cxpgNH6uAbTL0TIvRL9Lhr9Ytfks4' \ 

-H 'client: mC7u212kTMnjlqfVep4wXLN5mzg6M0bOimuMF1aP' \ 

-H 'content-type: application/json' \ 

-b 'private_content_version=b8237f2effac6044ec7631d61f058d7e; refreshToken=UVFDVUJBSkw3U28xVlhhbFBqVmZHdmIzb0dkMVlC; bearerToken=SjlRSGFNZ1FrNlNvZ09kRE8xOGxhRzhNeDdkM1Jp; initial_domain=c3RhZ2luZy5yeXNlLnRvZGF5; 

jwt_token=ZXlKaGJHY2lPaUpJVXpJMU5pSXNJblI1Y0NJNklrcFhWQ0o5LmV5SjFjMlZ5WDJsa0lqb3hOVFV3 TENKamJHbGxiblJmZEhsd1pTSTZJbkIxWW14cFl5SXNJbVY0Y0dseWVWOTBhVzFsSWpvaU1qQXlOaTB4T WkweU5DQXdPVG8wTWpvME9DNDBOalUzTkRJck1EQTZNREFpTENKcWRHa2lPaUpLT1ZGSVlVMW5VV3 MyVTI5blQyUkVUekU0YkdGSE9FMTROMlF6VW1raWZRLmlnQnZrZXZQRkxxclg2Y3hwZ05INnVBYlRMMFR JdlJMOUxocjlZdGZrczQ=' \ 

-H 'disable-log: true' \ 

-H 'organisation: 1193' \ 

-H 'origin: https://staging.ryse.today' \ 

-H 'priority: u=1, i' \ 

-H 'referer: https://staging.ryse.today/admin/screen/187/Orders' \ 

-H 'sec-ch-ua: "Not=A?Brand";v="99", "Google Chrome";v="151", "Chromium";v="151"' \ 

-H 'sec-ch-ua-mobile: ?0' \ 

-H 'sec-ch-ua-platform: "Linux"' \ 

-H 'sec-fetch-dest: empty' \ 

- -H 'sec-fetch-mode: cors' \ 

-H 'sec-fetch-site: same-origin' \ 

26 / 66 

-H 'user-agent: Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/151.0.0.0 Safari/537.36' \ 

--data-raw '{"data":{"user_pk":null},"organisation":1193,"domain":"newhotelpen"}' 

curl --url 'https://staging.ryse.today/sl-api/process/webapi_handler/customer-orderlist' \ 

-H 'accept: application/json' \ 

-H 'accept-language: en-US,en;q=0.9' \ 

-H 'authorization: Token 

eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjoxNTUwLCJjbGllbnRfdHlwZSI6InB1YmxpYyIsImV4c GlyeV90aW1lIjoiMjAyNi0xMi0yNCAwOTo0Mjo0OC40NjU3NDIrMDA6MDAiLCJqdGkiOiJKOVFIYU1nUWs2 U29nT2RETzE4bGFHOE14N2QzUmkifQ.igBvkevPFLqrX6cxpgNH6uAbTL0TIvRL9Lhr9Ytfks4' \ 

-H 'client: mC7u212kTMnjlqfVep4wXLN5mzg6M0bOimuMF1aP' \ 

-H 'content-type: application/json' \ 

-b 'private_content_version=b8237f2effac6044ec7631d61f058d7e; refreshToken=UVFDVUJBSkw3U28xVlhhbFBqVmZHdmIzb0dkMVlC; bearerToken=SjlRSGFNZ1FrNlNvZ09kRE8xOGxhRzhNeDdkM1Jp; 

initial_domain=c3RhZ2luZy5yeXNlLnRvZGF5; 

jwt_token=ZXlKaGJHY2lPaUpJVXpJMU5pSXNJblI1Y0NJNklrcFhWQ0o5LmV5SjFjMlZ5WDJsa0lqb3hOVFV3 TENKamJHbGxiblJmZEhsd1pTSTZJbkIxWW14cFl5SXNJbVY0Y0dseWVWOTBhVzFsSWpvaU1qQXlOaTB4T WkweU5DQXdPVG8wTWpvME9DNDBOalUzTkRJck1EQTZNREFpTENKcWRHa2lPaUpLT1ZGSVlVMW5VV3 MyVTI5blQyUkVUekU0YkdGSE9FMTROMlF6VW1raWZRLmlnQnZrZXZQRkxxclg2Y3hwZ05INnVBYlRMMFR JdlJMOUxocjlZdGZrczQ=' \ 

-H 'disable-log: true' \ 

-H 'organisation: 1193' \ 

-H 'origin: https://staging.ryse.today' \ 

-H 'priority: u=1, i' \ 

-H 'referer: https://staging.ryse.today/admin/screen/187/Orders' \ 

-H 'sec-ch-ua: "Not=A?Brand";v="99", "Google Chrome";v="151", "Chromium";v="151"' \ 

- -H 'sec-ch-ua-mobile: ?0' \ 

- -H 'sec-ch-ua-platform: "Linux"' \ 

- -H 'sec-fetch-dest: empty' \ 

-H 'sec-fetch-mode: cors' \ 

27 / 66 

-H 'sec-fetch-site: same-origin' \ 

-H 'user-agent: Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/151.0.0.0 Safari/537.36' \ 

--data-raw '{"data":{"page_size":20,"page":1,"user_pk":null},"domain":"newhotelpen"}' 

curl --url 'https://staging.ryse.today/konect/v1/connectors/sync/product_get/' \ 

-H 'accept: application/json' \ 

-H 'accept-language: en-US,en;q=0.9' \ 

-H 'authorization: Token 

eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjoxNTUwLCJjbGllbnRfdHlwZSI6InB1YmxpYyIsImV4c GlyeV90aW1lIjoiMjAyNi0xMi0yNCAwOTo0Mjo0OC40NjU3NDIrMDA6MDAiLCJqdGkiOiJKOVFIYU1nUWs2 U29nT2RETzE4bGFHOE14N2QzUmkifQ.igBvkevPFLqrX6cxpgNH6uAbTL0TIvRL9Lhr9Ytfks4' \ 

-H 'client: mC7u212kTMnjlqfVep4wXLN5mzg6M0bOimuMF1aP' \ 

-H 'content-type: application/json' \ 

-b 'private_content_version=b8237f2effac6044ec7631d61f058d7e; refreshToken=UVFDVUJBSkw3U28xVlhhbFBqVmZHdmIzb0dkMVlC; bearerToken=SjlRSGFNZ1FrNlNvZ09kRE8xOGxhRzhNeDdkM1Jp; initial_domain=c3RhZ2luZy5yeXNlLnRvZGF5; 

jwt_token=ZXlKaGJHY2lPaUpJVXpJMU5pSXNJblI1Y0NJNklrcFhWQ0o5LmV5SjFjMlZ5WDJsa0lqb3hOVFV3 TENKamJHbGxiblJmZEhsd1pTSTZJbkIxWW14cFl5SXNJbVY0Y0dseWVWOTBhVzFsSWpvaU1qQXlOaTB4T WkweU5DQXdPVG8wTWpvME9DNDBOalUzTkRJck1EQTZNREFpTENKcWRHa2lPaUpLT1ZGSVlVMW5VV3 MyVTI5blQyUkVUekU0YkdGSE9FMTROMlF6VW1raWZRLmlnQnZrZXZQRkxxclg2Y3hwZ05INnVBYlRMMFR JdlJMOUxocjlZdGZrczQ=' \ 

-H 'disable-log: true' \ 

-H 'organisation: 1193' \ 

-H 'origin: https://staging.ryse.today' \ 

-H 'priority: u=1, i' \ 

-H 'referer: https://staging.ryse.today/admin/screen/187/Orders' \ 

-H 'sec-ch-ua: "Not=A?Brand";v="99", "Google Chrome";v="151", "Chromium";v="151"' \ 

-H 'sec-ch-ua-mobile: ?0' \ 

-H 'sec-ch-ua-platform: "Linux"' \ 

- -H 'sec-fetch-dest: empty' \ 

28 / 66 

-H 'sec-fetch-mode: cors' \ 

- -H 'sec-fetch-site: same-origin' \ 

-H 'user-agent: Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/151.0.0.0 Safari/537.36' \ 

--data-raw '{"page":1,"page_size":20,"domain":"newhotelpen"}' 

curl --url 'https://staging.ryse.today/sl-api/process/webapi_handler/customer-orderlist' \ 

- -H 'accept: application/json' \ 

- -H 'accept-language: en-US,en;q=0.9' \ 

-H 'authorization: Token 

eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjoxNTUwLCJjbGllbnRfdHlwZSI6InB1YmxpYyIsImV4c GlyeV90aW1lIjoiMjAyNi0xMi0yNCAwOTo0Mjo0OC40NjU3NDIrMDA6MDAiLCJqdGkiOiJKOVFIYU1nUWs2 U29nT2RETzE4bGFHOE14N2QzUmkifQ.igBvkevPFLqrX6cxpgNH6uAbTL0TIvRL9Lhr9Ytfks4' \ 

- -H 'client: mC7u212kTMnjlqfVep4wXLN5mzg6M0bOimuMF1aP' \ 

- -H 'content-type: application/json' \ 

-b 'private_content_version=b8237f2effac6044ec7631d61f058d7e; refreshToken=UVFDVUJBSkw3U28xVlhhbFBqVmZHdmIzb0dkMVlC; bearerToken=SjlRSGFNZ1FrNlNvZ09kRE8xOGxhRzhNeDdkM1Jp; initial_domain=c3RhZ2luZy5yeXNlLnRvZGF5; 

jwt_token=ZXlKaGJHY2lPaUpJVXpJMU5pSXNJblI1Y0NJNklrcFhWQ0o5LmV5SjFjMlZ5WDJsa0lqb3hOVFV3 TENKamJHbGxiblJmZEhsd1pTSTZJbkIxWW14cFl5SXNJbVY0Y0dseWVWOTBhVzFsSWpvaU1qQXlOaTB4T WkweU5DQXdPVG8wTWpvME9DNDBOalUzTkRJck1EQTZNREFpTENKcWRHa2lPaUpLT1ZGSVlVMW5VV3 MyVTI5blQyUkVUekU0YkdGSE9FMTROMlF6VW1raWZRLmlnQnZrZXZQRkxxclg2Y3hwZ05INnVBYlRMMFR JdlJMOUxocjlZdGZrczQ=' \ 

-H 'disable-log: true' \ 

-H 'organisation: 1193' \ 

- -H 'origin: https://staging.ryse.today' \ 

- -H 'priority: u=1, i' \ 

- -H 'referer: https://staging.ryse.today/admin/screen/187/Orders' \ 

-H 'sec-ch-ua: "Not=A?Brand";v="99", "Google Chrome";v="151", "Chromium";v="151"' \ 

- -H 'sec-ch-ua-mobile: ?0' \ 

- -H 'sec-ch-ua-platform: "Linux"' \ 

29 / 66 

-H 'sec-fetch-dest: empty' \ 

-H 'sec-fetch-mode: cors' \ 

-H 'sec-fetch-site: same-origin' \ 

-H 'user-agent: Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/151.0.0.0 Safari/537.36' \ 

--data-raw 

'{"data":{"page_size":20,"page":1,"user_pk":null,"search":"<customer-email@example.com>"},"do main":"newhotelpen"}' 

curl --url 'https://staging.ryse.today/konect/v1/connectors/sync/Cart_create_customer_details/' \ 

-H 'accept: application/json' \ 

-H 'accept-language: en-US,en;q=0.9' \ 

-H 'authorization: Token 

eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjoxNTUwLCJjbGllbnRfdHlwZSI6InB1YmxpYyIsImV4c GlyeV90aW1lIjoiMjAyNi0xMi0yNCAwOTo0Mjo0OC40NjU3NDIrMDA6MDAiLCJqdGkiOiJKOVFIYU1nUWs2 U29nT2RETzE4bGFHOE14N2QzUmkifQ.igBvkevPFLqrX6cxpgNH6uAbTL0TIvRL9Lhr9Ytfks4' \ 

-H 'client: mC7u212kTMnjlqfVep4wXLN5mzg6M0bOimuMF1aP' \ 

-H 'content-type: application/json' \ 

-b 'private_content_version=b8237f2effac6044ec7631d61f058d7e; refreshToken=UVFDVUJBSkw3U28xVlhhbFBqVmZHdmIzb0dkMVlC; bearerToken=SjlRSGFNZ1FrNlNvZ09kRE8xOGxhRzhNeDdkM1Jp; initial_domain=c3RhZ2luZy5yeXNlLnRvZGF5; 

jwt_token=ZXlKaGJHY2lPaUpJVXpJMU5pSXNJblI1Y0NJNklrcFhWQ0o5LmV5SjFjMlZ5WDJsa0lqb3hOVFV3 TENKamJHbGxiblJmZEhsd1pTSTZJbkIxWW14cFl5SXNJbVY0Y0dseWVWOTBhVzFsSWpvaU1qQXlOaTB4T WkweU5DQXdPVG8wTWpvME9DNDBOalUzTkRJck1EQTZNREFpTENKcWRHa2lPaUpLT1ZGSVlVMW5VV3 MyVTI5blQyUkVUekU0YkdGSE9FMTROMlF6VW1raWZRLmlnQnZrZXZQRkxxclg2Y3hwZ05INnVBYlRMMFR JdlJMOUxocjlZdGZrczQ=' \ 

-H 'disable-log: true' \ 

-H 'organisation: 1193' \ 

-H 'origin: https://staging.ryse.today' \ 

-H 'priority: u=1, i' \ 

- -H 'referer: https://staging.ryse.today/admin/screen/187/Orders' \ 

- -H 'sec-ch-ua: "Not=A?Brand";v="99", "Google Chrome";v="151", "Chromium";v="151"' \ 

30 / 66 

-H 'sec-ch-ua-mobile: ?0' \ 

-H 'sec-ch-ua-platform: "Linux"' \ 

-H 'sec-fetch-dest: empty' \ 

-H 'sec-fetch-mode: cors' \ 

-H 'sec-fetch-site: same-origin' \ 

-H 'user-agent: Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/151.0.0.0 Safari/537.36' \ 

--data-raw 

'{"organisation":null,"customer_id":784,"is_complimentary":false,"domain":"newhotelpen"}' 

curl --url 'https://staging.ryse.today/konect/v1/connectors/sync/Cart_create_new/' \ 

- -H 'accept: application/json' \ 

-H 'accept-language: en-US,en;q=0.9' \ 

- -H 'authorization: Token 

eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjoxNTUwLCJjbGllbnRfdHlwZSI6InB1YmxpYyIsImV4c GlyeV90aW1lIjoiMjAyNi0xMi0yNCAwOTo0Mjo0OC40NjU3NDIrMDA6MDAiLCJqdGkiOiJKOVFIYU1nUWs2 U29nT2RETzE4bGFHOE14N2QzUmkifQ.igBvkevPFLqrX6cxpgNH6uAbTL0TIvRL9Lhr9Ytfks4' \ 

- -H 'client: mC7u212kTMnjlqfVep4wXLN5mzg6M0bOimuMF1aP' \ 

- -H 'content-type: application/json' \ 

-b 'private_content_version=b8237f2effac6044ec7631d61f058d7e; refreshToken=UVFDVUJBSkw3U28xVlhhbFBqVmZHdmIzb0dkMVlC; bearerToken=SjlRSGFNZ1FrNlNvZ09kRE8xOGxhRzhNeDdkM1Jp; initial_domain=c3RhZ2luZy5yeXNlLnRvZGF5; 

jwt_token=ZXlKaGJHY2lPaUpJVXpJMU5pSXNJblI1Y0NJNklrcFhWQ0o5LmV5SjFjMlZ5WDJsa0lqb3hOVFV3 TENKamJHbGxiblJmZEhsd1pTSTZJbkIxWW14cFl5SXNJbVY0Y0dseWVWOTBhVzFsSWpvaU1qQXlOaTB4T WkweU5DQXdPVG8wTWpvME9DNDBOalUzTkRJck1EQTZNREFpTENKcWRHa2lPaUpLT1ZGSVlVMW5VV3 MyVTI5blQyUkVUekU0YkdGSE9FMTROMlF6VW1raWZRLmlnQnZrZXZQRkxxclg2Y3hwZ05INnVBYlRMMFR JdlJMOUxocjlZdGZrczQ=' \ 

- -H 'disable-log: true' \ 

- -H 'organisation: 1193' \ 

- -H 'origin: https://staging.ryse.today' \ 

- -H 'priority: u=1, i' \ 

31 / 66 

-H 'referer: https://staging.ryse.today/admin/screen/187/Orders' \ 

-H 'sec-ch-ua: "Not=A?Brand";v="99", "Google Chrome";v="151", "Chromium";v="151"' \ 

-H 'sec-ch-ua-mobile: ?0' \ 

-H 'sec-ch-ua-platform: "Linux"' \ 

-H 'sec-fetch-dest: empty' \ 

-H 'sec-fetch-mode: cors' \ 

-H 'sec-fetch-site: same-origin' \ 

-H 'user-agent: Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/151.0.0.0 Safari/537.36' \ 

--data-raw 

'{"organisation":null,"customer_id":784,"is_complimentary":false,"domain":"newhotelpen"}' 

curl --url 'https://staging.ryse.today/konect/v1/connectors/sync/update-recpient-details/' \ 

-H 'accept: application/json' \ 

-H 'accept-language: en-US,en;q=0.9' \ 

-H 'authorization: Token 

eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjoxNTUwLCJjbGllbnRfdHlwZSI6InB1YmxpYyIsImV4c GlyeV90aW1lIjoiMjAyNi0xMi0yNCAwOTo0Mjo0OC40NjU3NDIrMDA6MDAiLCJqdGkiOiJKOVFIYU1nUWs2 U29nT2RETzE4bGFHOE14N2QzUmkifQ.igBvkevPFLqrX6cxpgNH6uAbTL0TIvRL9Lhr9Ytfks4' \ 

-H 'client: mC7u212kTMnjlqfVep4wXLN5mzg6M0bOimuMF1aP' \ 

-H 'content-type: application/json' \ 

-b 'private_content_version=b8237f2effac6044ec7631d61f058d7e; refreshToken=UVFDVUJBSkw3U28xVlhhbFBqVmZHdmIzb0dkMVlC; bearerToken=SjlRSGFNZ1FrNlNvZ09kRE8xOGxhRzhNeDdkM1Jp; initial_domain=c3RhZ2luZy5yeXNlLnRvZGF5; 

jwt_token=ZXlKaGJHY2lPaUpJVXpJMU5pSXNJblI1Y0NJNklrcFhWQ0o5LmV5SjFjMlZ5WDJsa0lqb3hOVFV3 TENKamJHbGxiblJmZEhsd1pTSTZJbkIxWW14cFl5SXNJbVY0Y0dseWVWOTBhVzFsSWpvaU1qQXlOaTB4T WkweU5DQXdPVG8wTWpvME9DNDBOalUzTkRJck1EQTZNREFpTENKcWRHa2lPaUpLT1ZGSVlVMW5VV3 MyVTI5blQyUkVUekU0YkdGSE9FMTROMlF6VW1raWZRLmlnQnZrZXZQRkxxclg2Y3hwZ05INnVBYlRMMFR JdlJMOUxocjlZdGZrczQ=' \ 

- -H 'disable-log: true' \ 

-H 'organisation: 1193' \ 

32 / 66 

-H 'origin: https://staging.ryse.today' \ 

-H 'priority: u=1, i' \ 

-H 'referer: https://staging.ryse.today/admin/screen/187/Orders' \ 

-H 'sec-ch-ua: "Not=A?Brand";v="99", "Google Chrome";v="151", "Chromium";v="151"' \ 

-H 'sec-ch-ua-mobile: ?0' \ 

-H 'sec-ch-ua-platform: "Linux"' \ 

-H 'sec-fetch-dest: empty' \ 

-H 'sec-fetch-mode: cors' \ 

-H 'sec-fetch-site: same-origin' \ 

-H 'user-agent: Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/151.0.0.0 Safari/537.36' \ 

--data-raw '{"cart_id":8763,"is_complimentary":false,"customer_name":"Mayank 

Jaiswal","customer_email":"<customer-email@example.com>","customer_first_name":"Mayank"," customer_last_name":"Jaiswal","cartItems":{"groups":[{"shipment_type":"digital_delivery","items":[{"it em_id":null,"sku":"aascxxd","qty":1,"item_gifting_note":"","item_comment":"","virtual_name":"Mayan k 

Jaiswal","virtual_email":"<customer-email@example.com>","virtual_phone":"","virtual_company": "","virtual_delivery_date":"","virtual_delivery_time":""}]}]},"billing_address":{"address_line_1":"","telep hone":null,"city":"","postal_code":"","country":"","country_id":"","country_name":"","region":"","regio n_name":"","region_id":""},"domain":"newhotelpen"}' 

curl --url 'https://staging.ryse.today/konect/v1/connectors/sync/add-customer-details-copy/' \ 

-H 'accept: application/json' \ 

-H 'accept-language: en-US,en;q=0.9' \ 

-H 'authorization: Token 

eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjoxNTUwLCJjbGllbnRfdHlwZSI6InB1YmxpYyIsImV4c GlyeV90aW1lIjoiMjAyNi0xMi0yNCAwOTo0Mjo0OC40NjU3NDIrMDA6MDAiLCJqdGkiOiJKOVFIYU1nUWs2 U29nT2RETzE4bGFHOE14N2QzUmkifQ.igBvkevPFLqrX6cxpgNH6uAbTL0TIvRL9Lhr9Ytfks4' \ 

-H 'client: mC7u212kTMnjlqfVep4wXLN5mzg6M0bOimuMF1aP' \ 

- -H 'content-type: application/json' \ 

-b 'private_content_version=b8237f2effac6044ec7631d61f058d7e; refreshToken=UVFDVUJBSkw3U28xVlhhbFBqVmZHdmIzb0dkMVlC; bearerToken=SjlRSGFNZ1FrNlNvZ09kRE8xOGxhRzhNeDdkM1Jp; 

33 / 66 

initial_domain=c3RhZ2luZy5yeXNlLnRvZGF5; 

jwt_token=ZXlKaGJHY2lPaUpJVXpJMU5pSXNJblI1Y0NJNklrcFhWQ0o5LmV5SjFjMlZ5WDJsa0lqb3hOVFV3 TENKamJHbGxiblJmZEhsd1pTSTZJbkIxWW14cFl5SXNJbVY0Y0dseWVWOTBhVzFsSWpvaU1qQXlOaTB4T WkweU5DQXdPVG8wTWpvME9DNDBOalUzTkRJck1EQTZNREFpTENKcWRHa2lPaUpLT1ZGSVlVMW5VV3 MyVTI5blQyUkVUekU0YkdGSE9FMTROMlF6VW1raWZRLmlnQnZrZXZQRkxxclg2Y3hwZ05INnVBYlRMMFR JdlJMOUxocjlZdGZrczQ=' \ 

-H 'disable-log: true' \ 

-H 'organisation: 1193' \ 

-H 'origin: https://staging.ryse.today' \ 

-H 'priority: u=1, i' \ 

-H 'referer: https://staging.ryse.today/admin/screen/187/Orders' \ 

-H 'sec-ch-ua: "Not=A?Brand";v="99", "Google Chrome";v="151", "Chromium";v="151"' \ 

-H 'sec-ch-ua-mobile: ?0' \ 

-H 'sec-ch-ua-platform: "Linux"' \ 

-H 'sec-fetch-dest: empty' \ 

-H 'sec-fetch-mode: cors' \ 

-H 'sec-fetch-site: same-origin' \ 

-H 'user-agent: Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/151.0.0.0 Safari/537.36' \ 

--data-raw '{"cart_id":8763,"is_complimentary":false,"customer_name":"Mayank Jaiswal","customer_email":"<customer-email@example.com>","customer_first_name":"Mayank"," customer_last_name":"Jaiswal","cartItems":{"groups":[{"shipment_type":"digital_delivery","items":[{"it em_id":null,"sku":"aascxxd","qty":1,"item_gifting_note":"","item_comment":"","virtual_name":"Mayan k 

Jaiswal","virtual_email":"<customer-email@example.com>","virtual_phone":"","virtual_company": "","virtual_delivery_date":"","virtual_delivery_time":""}]}]},"billing_address":{"address_line_1":"","telep hone":null,"city":"","postal_code":"","country":"","country_id":"","country_name":"","region":"","regio n_name":"","region_id":""},"domain":"newhotelpen"}' 

curl --url 'https://staging.ryse.today/konect/v1/connectors/sync/get-cart-total/' \ 

-H 'accept: application/json' \ 

-H 'accept-language: en-US,en;q=0.9' \ 

34 / 66 

#### -H 'authorization: Token 

eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjoxNTUwLCJjbGllbnRfdHlwZSI6InB1YmxpYyIsImV4c GlyeV90aW1lIjoiMjAyNi0xMi0yNCAwOTo0Mjo0OC40NjU3NDIrMDA6MDAiLCJqdGkiOiJKOVFIYU1nUWs2 U29nT2RETzE4bGFHOE14N2QzUmkifQ.igBvkevPFLqrX6cxpgNH6uAbTL0TIvRL9Lhr9Ytfks4' \ 

-H 'client: mC7u212kTMnjlqfVep4wXLN5mzg6M0bOimuMF1aP' \ 

-H 'content-type: application/json' \ 

-b 'private_content_version=b8237f2effac6044ec7631d61f058d7e; refreshToken=UVFDVUJBSkw3U28xVlhhbFBqVmZHdmIzb0dkMVlC; bearerToken=SjlRSGFNZ1FrNlNvZ09kRE8xOGxhRzhNeDdkM1Jp; initial_domain=c3RhZ2luZy5yeXNlLnRvZGF5; 

jwt_token=ZXlKaGJHY2lPaUpJVXpJMU5pSXNJblI1Y0NJNklrcFhWQ0o5LmV5SjFjMlZ5WDJsa0lqb3hOVFV3 TENKamJHbGxiblJmZEhsd1pTSTZJbkIxWW14cFl5SXNJbVY0Y0dseWVWOTBhVzFsSWpvaU1qQXlOaTB4T WkweU5DQXdPVG8wTWpvME9DNDBOalUzTkRJck1EQTZNREFpTENKcWRHa2lPaUpLT1ZGSVlVMW5VV3 MyVTI5blQyUkVUekU0YkdGSE9FMTROMlF6VW1raWZRLmlnQnZrZXZQRkxxclg2Y3hwZ05INnVBYlRMMFR JdlJMOUxocjlZdGZrczQ=' \ 

-H 'disable-log: true' \ 

-H 'organisation: 1193' \ 

-H 'origin: https://staging.ryse.today' \ 

-H 'priority: u=1, i' \ 

-H 'referer: https://staging.ryse.today/admin/screen/187/Orders' \ 

-H 'sec-ch-ua: "Not=A?Brand";v="99", "Google Chrome";v="151", "Chromium";v="151"' \ 

-H 'sec-ch-ua-mobile: ?0' \ 

-H 'sec-ch-ua-platform: "Linux"' \ 

-H 'sec-fetch-dest: empty' \ 

-H 'sec-fetch-mode: cors' \ 

-H 'sec-fetch-site: same-origin' \ 

-H 'user-agent: Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/151.0.0.0 Safari/537.36' \ 

--data-raw '{"cart_id":8763,"customer_name":"Mayank 

Jaiswal","customer_email":"<customer-email@example.com>","customer_first_name":"Mayank"," customer_last_name":"Jaiswal","domain":"newhotelpen"}' 

curl --url 'https://staging.ryse.today/konect/v1/connectors/sync/get-payment-new/' \ 

35 / 66 

- -H 'accept: application/json' \ 

-H 'accept-language: en-US,en;q=0.9' \ 

- -H 'authorization: Token 

eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjoxNTUwLCJjbGllbnRfdHlwZSI6InB1YmxpYyIsImV4c GlyeV90aW1lIjoiMjAyNi0xMi0yNCAwOTo0Mjo0OC40NjU3NDIrMDA6MDAiLCJqdGkiOiJKOVFIYU1nUWs2 U29nT2RETzE4bGFHOE14N2QzUmkifQ.igBvkevPFLqrX6cxpgNH6uAbTL0TIvRL9Lhr9Ytfks4' \ 

-H 'client: mC7u212kTMnjlqfVep4wXLN5mzg6M0bOimuMF1aP' \ 

-H 'content-type: application/json' \ 

-b 'private_content_version=b8237f2effac6044ec7631d61f058d7e; refreshToken=UVFDVUJBSkw3U28xVlhhbFBqVmZHdmIzb0dkMVlC; bearerToken=SjlRSGFNZ1FrNlNvZ09kRE8xOGxhRzhNeDdkM1Jp; initial_domain=c3RhZ2luZy5yeXNlLnRvZGF5; 

jwt_token=ZXlKaGJHY2lPaUpJVXpJMU5pSXNJblI1Y0NJNklrcFhWQ0o5LmV5SjFjMlZ5WDJsa0lqb3hOVFV3 TENKamJHbGxiblJmZEhsd1pTSTZJbkIxWW14cFl5SXNJbVY0Y0dseWVWOTBhVzFsSWpvaU1qQXlOaTB4T WkweU5DQXdPVG8wTWpvME9DNDBOalUzTkRJck1EQTZNREFpTENKcWRHa2lPaUpLT1ZGSVlVMW5VV3 MyVTI5blQyUkVUekU0YkdGSE9FMTROMlF6VW1raWZRLmlnQnZrZXZQRkxxclg2Y3hwZ05INnVBYlRMMFR JdlJMOUxocjlZdGZrczQ=' \ 

-H 'disable-log: true' \ 

-H 'organisation: 1193' \ 

-H 'origin: https://staging.ryse.today' \ 

-H 'priority: u=1, i' \ 

-H 'referer: https://staging.ryse.today/admin/screen/187/Orders' \ 

-H 'sec-ch-ua: "Not=A?Brand";v="99", "Google Chrome";v="151", "Chromium";v="151"' \ 

-H 'sec-ch-ua-mobile: ?0' \ 

-H 'sec-ch-ua-platform: "Linux"' \ 

-H 'sec-fetch-dest: empty' \ 

-H 'sec-fetch-mode: cors' \ 

-H 'sec-fetch-site: same-origin' \ 

-H 'user-agent: Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/151.0.0.0 Safari/537.36' \ 

--data-raw 

'{"amount":"11445","cartId":8763,"cart_id":8763,"subtotal":"10000","coupon_id":null,"grand_total":"1 1445","orderPayload":[{"issue_type":"standard"}],"organisation":"","payment_mode":"card","total_am ount":"10000","voucher_code":null,"customer_name":"Mayank 

36 / 66 

Jaiswal","customer_email":"<customer-email@example.com>","voucher_amount":null,"is_compli mentary":false,"complementary_code":"100 percent discount 572","complimentary_reason":null,"domain":"newhotelpen"}' 

Order->flow  offline payment 

curl --url 'https://staging.ryse.today/api/v1/get-property-details-and-extra/' \ 

- -H 'accept: application/json' \ 

- -H 'accept-language: en-US,en;q=0.9' \ 

- -H 'authorization: Token 

eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjoxNTUwLCJjbGllbnRfdHlwZSI6InB1YmxpYyIsImV4c GlyeV90aW1lIjoiMjAyNi0xMi0yNCAwOTo0Mjo0OC40NjU3NDIrMDA6MDAiLCJqdGkiOiJKOVFIYU1nUWs2 U29nT2RETzE4bGFHOE14N2QzUmkifQ.igBvkevPFLqrX6cxpgNH6uAbTL0TIvRL9Lhr9Ytfks4' \ 

- -H 'client: mC7u212kTMnjlqfVep4wXLN5mzg6M0bOimuMF1aP' \ 

- -H 'content-type: application/json' \ 

- -b 'private_content_version=b8237f2effac6044ec7631d61f058d7e; refreshToken=UVFDVUJBSkw3U28xVlhhbFBqVmZHdmIzb0dkMVlC; 

37 / 66 

bearerToken=SjlRSGFNZ1FrNlNvZ09kRE8xOGxhRzhNeDdkM1Jp; initial_domain=c3RhZ2luZy5yeXNlLnRvZGF5; 

jwt_token=ZXlKaGJHY2lPaUpJVXpJMU5pSXNJblI1Y0NJNklrcFhWQ0o5LmV5SjFjMlZ5WDJsa0lqb3hOVFV3 TENKamJHbGxiblJmZEhsd1pTSTZJbkIxWW14cFl5SXNJbVY0Y0dseWVWOTBhVzFsSWpvaU1qQXlOaTB4T WkweU5DQXdPVG8wTWpvME9DNDBOalUzTkRJck1EQTZNREFpTENKcWRHa2lPaUpLT1ZGSVlVMW5VV3 MyVTI5blQyUkVUekU0YkdGSE9FMTROMlF6VW1raWZRLmlnQnZrZXZQRkxxclg2Y3hwZ05INnVBYlRMMFR JdlJMOUxocjlZdGZrczQ=' \ 

-H 'disable-log: true' \ 

-H 'organisation: 1193' \ 

-H 'origin: https://staging.ryse.today' \ 

-H 'priority: u=1, i' \ 

-H 'referer: https://staging.ryse.today/admin/screen/187/Orders' \ 

-H 'sec-ch-ua: "Not=A?Brand";v="99", "Google Chrome";v="151", "Chromium";v="151"' \ 

-H 'sec-ch-ua-mobile: ?0' \ 

-H 'sec-ch-ua-platform: "Linux"' \ 

-H 'sec-fetch-dest: empty' \ 

-H 'sec-fetch-mode: cors' \ 

-H 'sec-fetch-site: same-origin' \ 

-H 'user-agent: Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/151.0.0.0 Safari/537.36' \ 

--data-raw '{"data":{"page":1,"page_size":10,"user_pk":1550}}' 

curl --url 'https://staging.ryse.today/konect/v1/connectors/sync/get_toggle/' \ 

-H 'accept: application/json' \ 

- -H 'accept-language: en-US,en;q=0.9' \ 

-H 'authorization: Token 

eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjoxNTUwLCJjbGllbnRfdHlwZSI6InB1YmxpYyIsImV4c GlyeV90aW1lIjoiMjAyNi0xMi0yNCAwOTo0Mjo0OC40NjU3NDIrMDA6MDAiLCJqdGkiOiJKOVFIYU1nUWs2 U29nT2RETzE4bGFHOE14N2QzUmkifQ.igBvkevPFLqrX6cxpgNH6uAbTL0TIvRL9Lhr9Ytfks4' \ 

- -H 'client: mC7u212kTMnjlqfVep4wXLN5mzg6M0bOimuMF1aP' \ 

- -H 'content-type: application/json' \ 

38 / 66 

-b 'private_content_version=b8237f2effac6044ec7631d61f058d7e; refreshToken=UVFDVUJBSkw3U28xVlhhbFBqVmZHdmIzb0dkMVlC; bearerToken=SjlRSGFNZ1FrNlNvZ09kRE8xOGxhRzhNeDdkM1Jp; initial_domain=c3RhZ2luZy5yeXNlLnRvZGF5; 

jwt_token=ZXlKaGJHY2lPaUpJVXpJMU5pSXNJblI1Y0NJNklrcFhWQ0o5LmV5SjFjMlZ5WDJsa0lqb3hOVFV3 TENKamJHbGxiblJmZEhsd1pTSTZJbkIxWW14cFl5SXNJbVY0Y0dseWVWOTBhVzFsSWpvaU1qQXlOaTB4T WkweU5DQXdPVG8wTWpvME9DNDBOalUzTkRJck1EQTZNREFpTENKcWRHa2lPaUpLT1ZGSVlVMW5VV3 MyVTI5blQyUkVUekU0YkdGSE9FMTROMlF6VW1raWZRLmlnQnZrZXZQRkxxclg2Y3hwZ05INnVBYlRMMFR JdlJMOUxocjlZdGZrczQ=' \ 

-H 'disable-log: true' \ 

-H 'organisation: 1193' \ 

-H 'origin: https://staging.ryse.today' \ 

-H 'priority: u=1, i' \ 

-H 'referer: https://staging.ryse.today/admin/screen/187/Orders' \ 

-H 'sec-ch-ua: "Not=A?Brand";v="99", "Google Chrome";v="151", "Chromium";v="151"' \ 

-H 'sec-ch-ua-mobile: ?0' \ 

-H 'sec-ch-ua-platform: "Linux"' \ 

-H 'sec-fetch-dest: empty' \ 

-H 'sec-fetch-mode: cors' \ 

-H 'sec-fetch-site: same-origin' \ 

-H 'user-agent: Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/151.0.0.0 Safari/537.36' \ 

--data-raw '{"data":{"user_pk":null},"organisation":1193,"domain":"newhotelpen"}' 

curl --url 'https://staging.ryse.today/sl-api/process/webapi_handler/customer-orderlist' \ 

-H 'accept: application/json' \ 

-H 'accept-language: en-US,en;q=0.9' \ 

-H 'authorization: Token 

eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjoxNTUwLCJjbGllbnRfdHlwZSI6InB1YmxpYyIsImV4c GlyeV90aW1lIjoiMjAyNi0xMi0yNCAwOTo0Mjo0OC40NjU3NDIrMDA6MDAiLCJqdGkiOiJKOVFIYU1nUWs2 U29nT2RETzE4bGFHOE14N2QzUmkifQ.igBvkevPFLqrX6cxpgNH6uAbTL0TIvRL9Lhr9Ytfks4' \ 

- -H 'client: mC7u212kTMnjlqfVep4wXLN5mzg6M0bOimuMF1aP' \ 

39 / 66 

-H 'content-type: application/json' \ 

-b 'private_content_version=b8237f2effac6044ec7631d61f058d7e; refreshToken=UVFDVUJBSkw3U28xVlhhbFBqVmZHdmIzb0dkMVlC; bearerToken=SjlRSGFNZ1FrNlNvZ09kRE8xOGxhRzhNeDdkM1Jp; initial_domain=c3RhZ2luZy5yeXNlLnRvZGF5; 

jwt_token=ZXlKaGJHY2lPaUpJVXpJMU5pSXNJblI1Y0NJNklrcFhWQ0o5LmV5SjFjMlZ5WDJsa0lqb3hOVFV3 TENKamJHbGxiblJmZEhsd1pTSTZJbkIxWW14cFl5SXNJbVY0Y0dseWVWOTBhVzFsSWpvaU1qQXlOaTB4T WkweU5DQXdPVG8wTWpvME9DNDBOalUzTkRJck1EQTZNREFpTENKcWRHa2lPaUpLT1ZGSVlVMW5VV3 MyVTI5blQyUkVUekU0YkdGSE9FMTROMlF6VW1raWZRLmlnQnZrZXZQRkxxclg2Y3hwZ05INnVBYlRMMFR JdlJMOUxocjlZdGZrczQ=' \ 

-H 'disable-log: true' \ 

-H 'organisation: 1193' \ 

-H 'origin: https://staging.ryse.today' \ 

-H 'priority: u=1, i' \ 

-H 'referer: https://staging.ryse.today/admin/screen/187/Orders' \ 

-H 'sec-ch-ua: "Not=A?Brand";v="99", "Google Chrome";v="151", "Chromium";v="151"' \ 

-H 'sec-ch-ua-mobile: ?0' \ 

-H 'sec-ch-ua-platform: "Linux"' \ 

-H 'sec-fetch-dest: empty' \ 

-H 'sec-fetch-mode: cors' \ 

-H 'sec-fetch-site: same-origin' \ 

-H 'user-agent: Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/151.0.0.0 Safari/537.36' \ 

--data-raw '{"data":{"page_size":20,"page":1,"user_pk":null},"domain":"newhotelpen"}' 

curl --url 'https://staging.ryse.today/konect/v1/connectors/sync/product_get/' \ 

-H 'accept: application/json' \ 

-H 'accept-language: en-US,en;q=0.9' \ 

-H 'authorization: Token 

eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjoxNTUwLCJjbGllbnRfdHlwZSI6InB1YmxpYyIsImV4c GlyeV90aW1lIjoiMjAyNi0xMi0yNCAwOTo0Mjo0OC40NjU3NDIrMDA6MDAiLCJqdGkiOiJKOVFIYU1nUWs2 U29nT2RETzE4bGFHOE14N2QzUmkifQ.igBvkevPFLqrX6cxpgNH6uAbTL0TIvRL9Lhr9Ytfks4' \ 

40 / 66 

-H 'client: mC7u212kTMnjlqfVep4wXLN5mzg6M0bOimuMF1aP' \ 

-H 'content-type: application/json' \ 

-b 'private_content_version=b8237f2effac6044ec7631d61f058d7e; refreshToken=UVFDVUJBSkw3U28xVlhhbFBqVmZHdmIzb0dkMVlC; bearerToken=SjlRSGFNZ1FrNlNvZ09kRE8xOGxhRzhNeDdkM1Jp; initial_domain=c3RhZ2luZy5yeXNlLnRvZGF5; 

jwt_token=ZXlKaGJHY2lPaUpJVXpJMU5pSXNJblI1Y0NJNklrcFhWQ0o5LmV5SjFjMlZ5WDJsa0lqb3hOVFV3 TENKamJHbGxiblJmZEhsd1pTSTZJbkIxWW14cFl5SXNJbVY0Y0dseWVWOTBhVzFsSWpvaU1qQXlOaTB4T WkweU5DQXdPVG8wTWpvME9DNDBOalUzTkRJck1EQTZNREFpTENKcWRHa2lPaUpLT1ZGSVlVMW5VV3 MyVTI5blQyUkVUekU0YkdGSE9FMTROMlF6VW1raWZRLmlnQnZrZXZQRkxxclg2Y3hwZ05INnVBYlRMMFR JdlJMOUxocjlZdGZrczQ=' \ 

-H 'disable-log: true' \ 

-H 'organisation: 1193' \ 

-H 'origin: https://staging.ryse.today' \ 

-H 'priority: u=1, i' \ 

-H 'referer: https://staging.ryse.today/admin/screen/187/Orders' \ 

-H 'sec-ch-ua: "Not=A?Brand";v="99", "Google Chrome";v="151", "Chromium";v="151"' \ 

-H 'sec-ch-ua-mobile: ?0' \ 

-H 'sec-ch-ua-platform: "Linux"' \ 

-H 'sec-fetch-dest: empty' \ 

-H 'sec-fetch-mode: cors' \ 

-H 'sec-fetch-site: same-origin' \ 

-H 'user-agent: Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/151.0.0.0 Safari/537.36' \ 

--data-raw '{"page":1,"page_size":20,"domain":"newhotelpen"}' 

curl --url 'https://staging.ryse.today/konect/v1/connectors/sync/Cart_create_customer_details/' \ 

-H 'accept: application/json' \ 

-H 'accept-language: en-US,en;q=0.9' \ 

41 / 66 

#### -H 'authorization: Token 

eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjoxNTUwLCJjbGllbnRfdHlwZSI6InB1YmxpYyIsImV4c GlyeV90aW1lIjoiMjAyNi0xMi0yNCAwOTo0Mjo0OC40NjU3NDIrMDA6MDAiLCJqdGkiOiJKOVFIYU1nUWs2 U29nT2RETzE4bGFHOE14N2QzUmkifQ.igBvkevPFLqrX6cxpgNH6uAbTL0TIvRL9Lhr9Ytfks4' \ 

-H 'client: mC7u212kTMnjlqfVep4wXLN5mzg6M0bOimuMF1aP' \ 

-H 'content-type: application/json' \ 

-b 'private_content_version=b8237f2effac6044ec7631d61f058d7e; refreshToken=UVFDVUJBSkw3U28xVlhhbFBqVmZHdmIzb0dkMVlC; bearerToken=SjlRSGFNZ1FrNlNvZ09kRE8xOGxhRzhNeDdkM1Jp; initial_domain=c3RhZ2luZy5yeXNlLnRvZGF5; 

jwt_token=ZXlKaGJHY2lPaUpJVXpJMU5pSXNJblI1Y0NJNklrcFhWQ0o5LmV5SjFjMlZ5WDJsa0lqb3hOVFV3 TENKamJHbGxiblJmZEhsd1pTSTZJbkIxWW14cFl5SXNJbVY0Y0dseWVWOTBhVzFsSWpvaU1qQXlOaTB4T WkweU5DQXdPVG8wTWpvME9DNDBOalUzTkRJck1EQTZNREFpTENKcWRHa2lPaUpLT1ZGSVlVMW5VV3 MyVTI5blQyUkVUekU0YkdGSE9FMTROMlF6VW1raWZRLmlnQnZrZXZQRkxxclg2Y3hwZ05INnVBYlRMMFR JdlJMOUxocjlZdGZrczQ=' \ 

-H 'disable-log: true' \ 

-H 'organisation: 1193' \ 

-H 'origin: https://staging.ryse.today' \ 

-H 'priority: u=1, i' \ 

-H 'referer: https://staging.ryse.today/admin/screen/187/Orders' \ 

-H 'sec-ch-ua: "Not=A?Brand";v="99", "Google Chrome";v="151", "Chromium";v="151"' \ 

-H 'sec-ch-ua-mobile: ?0' \ 

-H 'sec-ch-ua-platform: "Linux"' \ 

-H 'sec-fetch-dest: empty' \ 

-H 'sec-fetch-mode: cors' \ 

-H 'sec-fetch-site: same-origin' \ 

-H 'user-agent: Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/151.0.0.0 Safari/537.36' \ 

--data-raw 

'{"organisation":null,"customer_id":784,"is_complimentary":false,"domain":"newhotelpen"}' 

curl --url 'https://staging.ryse.today/konect/v1/connectors/sync/Cart_create_new/' \ 

42 / 66 

- -H 'accept: application/json' \ 

-H 'accept-language: en-US,en;q=0.9' \ 

- -H 'authorization: Token 

eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjoxNTUwLCJjbGllbnRfdHlwZSI6InB1YmxpYyIsImV4c GlyeV90aW1lIjoiMjAyNi0xMi0yNCAwOTo0Mjo0OC40NjU3NDIrMDA6MDAiLCJqdGkiOiJKOVFIYU1nUWs2 U29nT2RETzE4bGFHOE14N2QzUmkifQ.igBvkevPFLqrX6cxpgNH6uAbTL0TIvRL9Lhr9Ytfks4' \ 

-H 'client: mC7u212kTMnjlqfVep4wXLN5mzg6M0bOimuMF1aP' \ 

-H 'content-type: application/json' \ 

-b 'private_content_version=b8237f2effac6044ec7631d61f058d7e; refreshToken=UVFDVUJBSkw3U28xVlhhbFBqVmZHdmIzb0dkMVlC; bearerToken=SjlRSGFNZ1FrNlNvZ09kRE8xOGxhRzhNeDdkM1Jp; initial_domain=c3RhZ2luZy5yeXNlLnRvZGF5; 

jwt_token=ZXlKaGJHY2lPaUpJVXpJMU5pSXNJblI1Y0NJNklrcFhWQ0o5LmV5SjFjMlZ5WDJsa0lqb3hOVFV3 TENKamJHbGxiblJmZEhsd1pTSTZJbkIxWW14cFl5SXNJbVY0Y0dseWVWOTBhVzFsSWpvaU1qQXlOaTB4T WkweU5DQXdPVG8wTWpvME9DNDBOalUzTkRJck1EQTZNREFpTENKcWRHa2lPaUpLT1ZGSVlVMW5VV3 MyVTI5blQyUkVUekU0YkdGSE9FMTROMlF6VW1raWZRLmlnQnZrZXZQRkxxclg2Y3hwZ05INnVBYlRMMFR JdlJMOUxocjlZdGZrczQ=' \ 

-H 'disable-log: true' \ 

-H 'organisation: 1193' \ 

-H 'origin: https://staging.ryse.today' \ 

-H 'priority: u=1, i' \ 

-H 'referer: https://staging.ryse.today/admin/screen/187/Orders' \ 

-H 'sec-ch-ua: "Not=A?Brand";v="99", "Google Chrome";v="151", "Chromium";v="151"' \ 

-H 'sec-ch-ua-mobile: ?0' \ 

-H 'sec-ch-ua-platform: "Linux"' \ 

-H 'sec-fetch-dest: empty' \ 

-H 'sec-fetch-mode: cors' \ 

-H 'sec-fetch-site: same-origin' \ 

-H 'user-agent: Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/151.0.0.0 Safari/537.36' \ 

--data-raw 

'{"organisation":null,"customer_id":784,"is_complimentary":false,"domain":"newhotelpen"}' 

43 / 66 

curl --url 'https://staging.ryse.today/sl-api/process/webapi_handler/customer-orderlist' \ 

-H 'accept: application/json' \ 

-H 'accept-language: en-US,en;q=0.9' \ 

-H 'authorization: Token 

eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjoxNTUwLCJjbGllbnRfdHlwZSI6InB1YmxpYyIsImV4c GlyeV90aW1lIjoiMjAyNi0xMi0yNCAwOTo0Mjo0OC40NjU3NDIrMDA6MDAiLCJqdGkiOiJKOVFIYU1nUWs2 U29nT2RETzE4bGFHOE14N2QzUmkifQ.igBvkevPFLqrX6cxpgNH6uAbTL0TIvRL9Lhr9Ytfks4' \ 

- -H 'client: mC7u212kTMnjlqfVep4wXLN5mzg6M0bOimuMF1aP' \ 

- -H 'content-type: application/json' \ 

-b 'private_content_version=b8237f2effac6044ec7631d61f058d7e; refreshToken=UVFDVUJBSkw3U28xVlhhbFBqVmZHdmIzb0dkMVlC; bearerToken=SjlRSGFNZ1FrNlNvZ09kRE8xOGxhRzhNeDdkM1Jp; initial_domain=c3RhZ2luZy5yeXNlLnRvZGF5; 

jwt_token=ZXlKaGJHY2lPaUpJVXpJMU5pSXNJblI1Y0NJNklrcFhWQ0o5LmV5SjFjMlZ5WDJsa0lqb3hOVFV3 TENKamJHbGxiblJmZEhsd1pTSTZJbkIxWW14cFl5SXNJbVY0Y0dseWVWOTBhVzFsSWpvaU1qQXlOaTB4T WkweU5DQXdPVG8wTWpvME9DNDBOalUzTkRJck1EQTZNREFpTENKcWRHa2lPaUpLT1ZGSVlVMW5VV3 MyVTI5blQyUkVUekU0YkdGSE9FMTROMlF6VW1raWZRLmlnQnZrZXZQRkxxclg2Y3hwZ05INnVBYlRMMFR JdlJMOUxocjlZdGZrczQ=' \ 

-H 'disable-log: true' \ 

-H 'organisation: 1193' \ 

-H 'origin: https://staging.ryse.today' \ 

-H 'priority: u=1, i' \ 

-H 'referer: https://staging.ryse.today/admin/screen/187/Orders' \ 

-H 'sec-ch-ua: "Not=A?Brand";v="99", "Google Chrome";v="151", "Chromium";v="151"' \ 

-H 'sec-ch-ua-mobile: ?0' \ 

-H 'sec-ch-ua-platform: "Linux"' \ 

-H 'sec-fetch-dest: empty' \ 

-H 'sec-fetch-mode: cors' \ 

-H 'sec-fetch-site: same-origin' \ 

-H 'user-agent: Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/151.0.0.0 Safari/537.36' \ 

44 / 66 

--data-raw 

'{"data":{"page_size":20,"page":1,"user_pk":null,"search":"<customer-email@example.com>"},"do main":"newhotelpen"}' 

curl --url 'https://staging.ryse.today/konect/v1/connectors/sync/update-recpient-details/' \ 

- -H 'accept: application/json' \ 

-H 'accept-language: en-US,en;q=0.9' \ 

-H 'authorization: Token 

eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjoxNTUwLCJjbGllbnRfdHlwZSI6InB1YmxpYyIsImV4c GlyeV90aW1lIjoiMjAyNi0xMi0yNCAwOTo0Mjo0OC40NjU3NDIrMDA6MDAiLCJqdGkiOiJKOVFIYU1nUWs2 U29nT2RETzE4bGFHOE14N2QzUmkifQ.igBvkevPFLqrX6cxpgNH6uAbTL0TIvRL9Lhr9Ytfks4' \ 

-H 'client: mC7u212kTMnjlqfVep4wXLN5mzg6M0bOimuMF1aP' \ 

-H 'content-type: application/json' \ 

-b 'private_content_version=b8237f2effac6044ec7631d61f058d7e; refreshToken=UVFDVUJBSkw3U28xVlhhbFBqVmZHdmIzb0dkMVlC; bearerToken=SjlRSGFNZ1FrNlNvZ09kRE8xOGxhRzhNeDdkM1Jp; initial_domain=c3RhZ2luZy5yeXNlLnRvZGF5; 

jwt_token=ZXlKaGJHY2lPaUpJVXpJMU5pSXNJblI1Y0NJNklrcFhWQ0o5LmV5SjFjMlZ5WDJsa0lqb3hOVFV3 TENKamJHbGxiblJmZEhsd1pTSTZJbkIxWW14cFl5SXNJbVY0Y0dseWVWOTBhVzFsSWpvaU1qQXlOaTB4T WkweU5DQXdPVG8wTWpvME9DNDBOalUzTkRJck1EQTZNREFpTENKcWRHa2lPaUpLT1ZGSVlVMW5VV3 MyVTI5blQyUkVUekU0YkdGSE9FMTROMlF6VW1raWZRLmlnQnZrZXZQRkxxclg2Y3hwZ05INnVBYlRMMFR JdlJMOUxocjlZdGZrczQ=' \ 

-H 'disable-log: true' \ 

-H 'organisation: 1193' \ 

-H 'origin: https://staging.ryse.today' \ 

-H 'priority: u=1, i' \ 

-H 'referer: https://staging.ryse.today/admin/screen/187/Orders' \ 

-H 'sec-ch-ua: "Not=A?Brand";v="99", "Google Chrome";v="151", "Chromium";v="151"' \ 

- -H 'sec-ch-ua-mobile: ?0' \ 

- -H 'sec-ch-ua-platform: "Linux"' \ 

- -H 'sec-fetch-dest: empty' \ 

-H 'sec-fetch-mode: cors' \ 

45 / 66 

-H 'sec-fetch-site: same-origin' \ 

-H 'user-agent: Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/151.0.0.0 Safari/537.36' \ 

--data-raw '{"cart_id":8797,"is_complimentary":false,"customer_name":"Mayank Jaiswal","customer_email":"<customer-email@example.com>","customer_first_name":"Mayank"," customer_last_name":"Jaiswal","cartItems":{"groups":[{"shipment_type":"digital_delivery","items":[{"it em_id":null,"sku":"aascxxd","qty":1,"item_gifting_note":"","item_comment":"","virtual_name":"Mayan k 

Jaiswal","virtual_email":"<customer-email@example.com>","virtual_phone":"","virtual_company": "","virtual_delivery_date":"","virtual_delivery_time":""}]}]},"billing_address":{"address_line_1":"","telep hone":null,"city":"","postal_code":"","country":"","country_id":"","country_name":"","region":"","regio n_name":"","region_id":""},"domain":"newhotelpen"}' 

curl --url 'https://staging.ryse.today/konect/v1/connectors/sync/add-customer-details-copy/' \ 

- -H 'accept: application/json' \ 

-H 'accept-language: en-US,en;q=0.9' \ 

-H 'authorization: Token 

eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjoxNTUwLCJjbGllbnRfdHlwZSI6InB1YmxpYyIsImV4c GlyeV90aW1lIjoiMjAyNi0xMi0yNCAwOTo0Mjo0OC40NjU3NDIrMDA6MDAiLCJqdGkiOiJKOVFIYU1nUWs2 U29nT2RETzE4bGFHOE14N2QzUmkifQ.igBvkevPFLqrX6cxpgNH6uAbTL0TIvRL9Lhr9Ytfks4' \ 

-H 'client: mC7u212kTMnjlqfVep4wXLN5mzg6M0bOimuMF1aP' \ 

- -H 'content-type: application/json' \ 

-b 'private_content_version=b8237f2effac6044ec7631d61f058d7e; refreshToken=UVFDVUJBSkw3U28xVlhhbFBqVmZHdmIzb0dkMVlC; bearerToken=SjlRSGFNZ1FrNlNvZ09kRE8xOGxhRzhNeDdkM1Jp; initial_domain=c3RhZ2luZy5yeXNlLnRvZGF5; 

jwt_token=ZXlKaGJHY2lPaUpJVXpJMU5pSXNJblI1Y0NJNklrcFhWQ0o5LmV5SjFjMlZ5WDJsa0lqb3hOVFV3 TENKamJHbGxiblJmZEhsd1pTSTZJbkIxWW14cFl5SXNJbVY0Y0dseWVWOTBhVzFsSWpvaU1qQXlOaTB4T WkweU5DQXdPVG8wTWpvME9DNDBOalUzTkRJck1EQTZNREFpTENKcWRHa2lPaUpLT1ZGSVlVMW5VV3 MyVTI5blQyUkVUekU0YkdGSE9FMTROMlF6VW1raWZRLmlnQnZrZXZQRkxxclg2Y3hwZ05INnVBYlRMMFR JdlJMOUxocjlZdGZrczQ=' \ 

-H 'disable-log: true' \ 

-H 'organisation: 1193' \ 

-H 'origin: https://staging.ryse.today' \ 

- -H 'priority: u=1, i' \ 

46 / 66 

-H 'referer: https://staging.ryse.today/admin/screen/187/Orders' \ 

-H 'sec-ch-ua: "Not=A?Brand";v="99", "Google Chrome";v="151", "Chromium";v="151"' \ 

-H 'sec-ch-ua-mobile: ?0' \ 

-H 'sec-ch-ua-platform: "Linux"' \ 

-H 'sec-fetch-dest: empty' \ 

-H 'sec-fetch-mode: cors' \ 

-H 'sec-fetch-site: same-origin' \ 

-H 'user-agent: Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/151.0.0.0 Safari/537.36' \ 

--data-raw '{"cart_id":8797,"is_complimentary":false,"customer_name":"Mayank 

Jaiswal","customer_email":"<customer-email@example.com>","customer_first_name":"Mayank"," customer_last_name":"Jaiswal","cartItems":{"groups":[{"shipment_type":"digital_delivery","items":[{"it em_id":null,"sku":"aascxxd","qty":1,"item_gifting_note":"","item_comment":"","virtual_name":"Mayan k 

Jaiswal","virtual_email":"<customer-email@example.com>","virtual_phone":"","virtual_company": "","virtual_delivery_date":"","virtual_delivery_time":""}]}]},"billing_address":{"address_line_1":"","telep hone":null,"city":"","postal_code":"","country":"","country_id":"","country_name":"","region":"","regio n_name":"","region_id":""},"domain":"newhotelpen"}' 

curl --url 'https://staging.ryse.today/konect/v1/connectors/sync/get-cart-total/' \ 

-H 'accept: application/json' \ 

-H 'accept-language: en-US,en;q=0.9' \ 

- -H 'authorization: Token 

eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjoxNTUwLCJjbGllbnRfdHlwZSI6InB1YmxpYyIsImV4c GlyeV90aW1lIjoiMjAyNi0xMi0yNCAwOTo0Mjo0OC40NjU3NDIrMDA6MDAiLCJqdGkiOiJKOVFIYU1nUWs2 U29nT2RETzE4bGFHOE14N2QzUmkifQ.igBvkevPFLqrX6cxpgNH6uAbTL0TIvRL9Lhr9Ytfks4' \ 

- -H 'client: mC7u212kTMnjlqfVep4wXLN5mzg6M0bOimuMF1aP' \ 

- -H 'content-type: application/json' \ 

-b 'private_content_version=b8237f2effac6044ec7631d61f058d7e; refreshToken=UVFDVUJBSkw3U28xVlhhbFBqVmZHdmIzb0dkMVlC; bearerToken=SjlRSGFNZ1FrNlNvZ09kRE8xOGxhRzhNeDdkM1Jp; initial_domain=c3RhZ2luZy5yeXNlLnRvZGF5; 

jwt_token=ZXlKaGJHY2lPaUpJVXpJMU5pSXNJblI1Y0NJNklrcFhWQ0o5LmV5SjFjMlZ5WDJsa0lqb3hOVFV3 TENKamJHbGxiblJmZEhsd1pTSTZJbkIxWW14cFl5SXNJbVY0Y0dseWVWOTBhVzFsSWpvaU1qQXlOaTB4T WkweU5DQXdPVG8wTWpvME9DNDBOalUzTkRJck1EQTZNREFpTENKcWRHa2lPaUpLT1ZGSVlVMW5VV3 

47 / 66 

MyVTI5blQyUkVUekU0YkdGSE9FMTROMlF6VW1raWZRLmlnQnZrZXZQRkxxclg2Y3hwZ05INnVBYlRMMFR JdlJMOUxocjlZdGZrczQ=' \ 

-H 'disable-log: true' \ 

-H 'organisation: 1193' \ 

-H 'origin: https://staging.ryse.today' \ 

-H 'priority: u=1, i' \ 

-H 'referer: https://staging.ryse.today/admin/screen/187/Orders' \ 

-H 'sec-ch-ua: "Not=A?Brand";v="99", "Google Chrome";v="151", "Chromium";v="151"' \ 

-H 'sec-ch-ua-mobile: ?0' \ 

-H 'sec-ch-ua-platform: "Linux"' \ 

-H 'sec-fetch-dest: empty' \ 

-H 'sec-fetch-mode: cors' \ 

-H 'sec-fetch-site: same-origin' \ 

-H 'user-agent: Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/151.0.0.0 Safari/537.36' \ 

--data-raw '{"cart_id":8797,"customer_name":"Mayank 

Jaiswal","customer_email":"<customer-email@example.com>","customer_first_name":"Mayank"," customer_last_name":"Jaiswal","domain":"newhotelpen"}' 

curl --url 'https://staging.ryse.today/konect/v1/connectors/sync/get-payment-new/' \ 

-H 'accept: application/json' \ 

-H 'accept-language: en-US,en;q=0.9' \ 

-H 'authorization: Token 

eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjoxNTUwLCJjbGllbnRfdHlwZSI6InB1YmxpYyIsImV4c GlyeV90aW1lIjoiMjAyNi0xMi0yNCAwOTo0Mjo0OC40NjU3NDIrMDA6MDAiLCJqdGkiOiJKOVFIYU1nUWs2 U29nT2RETzE4bGFHOE14N2QzUmkifQ.igBvkevPFLqrX6cxpgNH6uAbTL0TIvRL9Lhr9Ytfks4' \ 

-H 'client: mC7u212kTMnjlqfVep4wXLN5mzg6M0bOimuMF1aP' \ 

-H 'content-type: application/json' \ 

-b 'private_content_version=b8237f2effac6044ec7631d61f058d7e; refreshToken=UVFDVUJBSkw3U28xVlhhbFBqVmZHdmIzb0dkMVlC; bearerToken=SjlRSGFNZ1FrNlNvZ09kRE8xOGxhRzhNeDdkM1Jp; 

48 / 66 

initial_domain=c3RhZ2luZy5yeXNlLnRvZGF5; 

jwt_token=ZXlKaGJHY2lPaUpJVXpJMU5pSXNJblI1Y0NJNklrcFhWQ0o5LmV5SjFjMlZ5WDJsa0lqb3hOVFV3 TENKamJHbGxiblJmZEhsd1pTSTZJbkIxWW14cFl5SXNJbVY0Y0dseWVWOTBhVzFsSWpvaU1qQXlOaTB4T WkweU5DQXdPVG8wTWpvME9DNDBOalUzTkRJck1EQTZNREFpTENKcWRHa2lPaUpLT1ZGSVlVMW5VV3 MyVTI5blQyUkVUekU0YkdGSE9FMTROMlF6VW1raWZRLmlnQnZrZXZQRkxxclg2Y3hwZ05INnVBYlRMMFR JdlJMOUxocjlZdGZrczQ=' \ 

-H 'disable-log: true' \ 

-H 'organisation: 1193' \ 

-H 'origin: https://staging.ryse.today' \ 

-H 'priority: u=1, i' \ 

-H 'referer: https://staging.ryse.today/admin/screen/187/Orders' \ 

-H 'sec-ch-ua: "Not=A?Brand";v="99", "Google Chrome";v="151", "Chromium";v="151"' \ 

-H 'sec-ch-ua-mobile: ?0' \ 

-H 'sec-ch-ua-platform: "Linux"' \ 

-H 'sec-fetch-dest: empty' \ 

-H 'sec-fetch-mode: cors' \ 

-H 'sec-fetch-site: same-origin' \ 

-H 'user-agent: Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/151.0.0.0 Safari/537.36' \ 

--data-raw 

'{"amount":"11445","cartId":8797,"cart_id":8797,"subtotal":"10000","coupon_id":null,"grand_total":"1 1445","orderPayload":[{"issue_type":"standard"}],"organisation":"","payment_mode":"cash","total_am ount":"10000","voucher_code":null,"customer_name":"Mayank Jaiswal","customer_email":"<customer-email@example.com>","voucher_amount":null,"is_compli mentary":false,"complementary_code":"100 percent discount 572","complimentary_reason":null,"domain":"newhotelpen"}' 

Order flow-> voucher payment 

49 / 66 

curl --url 'https://staging.ryse.today/api/v1/get-property-details-and-extra/' \ 

-H 'accept: application/json' \ 

-H 'accept-language: en-US,en;q=0.9' \ 

- -H 'authorization: Token 

eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjoxNTUwLCJjbGllbnRfdHlwZSI6InB1YmxpYyIsImV4c GlyeV90aW1lIjoiMjAyNi0xMi0yNCAwOTo0Mjo0OC40NjU3NDIrMDA6MDAiLCJqdGkiOiJKOVFIYU1nUWs2 U29nT2RETzE4bGFHOE14N2QzUmkifQ.igBvkevPFLqrX6cxpgNH6uAbTL0TIvRL9Lhr9Ytfks4' \ 

-H 'client: mC7u212kTMnjlqfVep4wXLN5mzg6M0bOimuMF1aP' \ 

-H 'content-type: application/json' \ 

-b 'private_content_version=b8237f2effac6044ec7631d61f058d7e; refreshToken=UVFDVUJBSkw3U28xVlhhbFBqVmZHdmIzb0dkMVlC; bearerToken=SjlRSGFNZ1FrNlNvZ09kRE8xOGxhRzhNeDdkM1Jp; initial_domain=c3RhZ2luZy5yeXNlLnRvZGF5; 

jwt_token=ZXlKaGJHY2lPaUpJVXpJMU5pSXNJblI1Y0NJNklrcFhWQ0o5LmV5SjFjMlZ5WDJsa0lqb3hOVFV3 TENKamJHbGxiblJmZEhsd1pTSTZJbkIxWW14cFl5SXNJbVY0Y0dseWVWOTBhVzFsSWpvaU1qQXlOaTB4T WkweU5DQXdPVG8wTWpvME9DNDBOalUzTkRJck1EQTZNREFpTENKcWRHa2lPaUpLT1ZGSVlVMW5VV3 MyVTI5blQyUkVUekU0YkdGSE9FMTROMlF6VW1raWZRLmlnQnZrZXZQRkxxclg2Y3hwZ05INnVBYlRMMFR JdlJMOUxocjlZdGZrczQ=' \ 

-H 'disable-log: true' \ 

-H 'organisation: 1193' \ 

-H 'origin: https://staging.ryse.today' \ 

-H 'priority: u=1, i' \ 

-H 'referer: https://staging.ryse.today/admin/screen/187/Orders' \ 

-H 'sec-ch-ua: "Not=A?Brand";v="99", "Google Chrome";v="151", "Chromium";v="151"' \ 

-H 'sec-ch-ua-mobile: ?0' \ 

-H 'sec-ch-ua-platform: "Linux"' \ 

-H 'sec-fetch-dest: empty' \ 

-H 'sec-fetch-mode: cors' \ 

-H 'sec-fetch-site: same-origin' \ 

-H 'user-agent: Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/151.0.0.0 Safari/537.36' \ 

50 / 66 

--data-raw '{"data":{"page":1,"page_size":10,"user_pk":1550}}' 

curl --url 'https://staging.ryse.today/konect/v1/connectors/sync/get_toggle/' \ 

-H 'accept: application/json' \ 

-H 'accept-language: en-US,en;q=0.9' \ 

-H 'authorization: Token 

eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjoxNTUwLCJjbGllbnRfdHlwZSI6InB1YmxpYyIsImV4c GlyeV90aW1lIjoiMjAyNi0xMi0yNCAwOTo0Mjo0OC40NjU3NDIrMDA6MDAiLCJqdGkiOiJKOVFIYU1nUWs2 U29nT2RETzE4bGFHOE14N2QzUmkifQ.igBvkevPFLqrX6cxpgNH6uAbTL0TIvRL9Lhr9Ytfks4' \ 

-H 'client: mC7u212kTMnjlqfVep4wXLN5mzg6M0bOimuMF1aP' \ 

-H 'content-type: application/json' \ 

-b 'private_content_version=b8237f2effac6044ec7631d61f058d7e; refreshToken=UVFDVUJBSkw3U28xVlhhbFBqVmZHdmIzb0dkMVlC; bearerToken=SjlRSGFNZ1FrNlNvZ09kRE8xOGxhRzhNeDdkM1Jp; initial_domain=c3RhZ2luZy5yeXNlLnRvZGF5; 

jwt_token=ZXlKaGJHY2lPaUpJVXpJMU5pSXNJblI1Y0NJNklrcFhWQ0o5LmV5SjFjMlZ5WDJsa0lqb3hOVFV3 TENKamJHbGxiblJmZEhsd1pTSTZJbkIxWW14cFl5SXNJbVY0Y0dseWVWOTBhVzFsSWpvaU1qQXlOaTB4T WkweU5DQXdPVG8wTWpvME9DNDBOalUzTkRJck1EQTZNREFpTENKcWRHa2lPaUpLT1ZGSVlVMW5VV3 MyVTI5blQyUkVUekU0YkdGSE9FMTROMlF6VW1raWZRLmlnQnZrZXZQRkxxclg2Y3hwZ05INnVBYlRMMFR JdlJMOUxocjlZdGZrczQ=' \ 

-H 'disable-log: true' \ 

-H 'organisation: 1193' \ 

-H 'origin: https://staging.ryse.today' \ 

-H 'priority: u=1, i' \ 

-H 'referer: https://staging.ryse.today/admin/screen/187/Orders' \ 

-H 'sec-ch-ua: "Not=A?Brand";v="99", "Google Chrome";v="151", "Chromium";v="151"' \ 

-H 'sec-ch-ua-mobile: ?0' \ 

- -H 'sec-ch-ua-platform: "Linux"' \ 

-H 'sec-fetch-dest: empty' \ 

- -H 'sec-fetch-mode: cors' \ 

-H 'sec-fetch-site: same-origin' \ 

51 / 66 

-H 'user-agent: Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/151.0.0.0 Safari/537.36' \ 

--data-raw '{"data":{"user_pk":null},"organisation":1193,"domain":"newhotelpen"}' 

curl --url 'https://staging.ryse.today/sl-api/process/webapi_handler/customer-orderlist' \ 

-H 'accept: application/json' \ 

-H 'accept-language: en-US,en;q=0.9' \ 

-H 'authorization: Token 

eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjoxNTUwLCJjbGllbnRfdHlwZSI6InB1YmxpYyIsImV4c GlyeV90aW1lIjoiMjAyNi0xMi0yNCAwOTo0Mjo0OC40NjU3NDIrMDA6MDAiLCJqdGkiOiJKOVFIYU1nUWs2 U29nT2RETzE4bGFHOE14N2QzUmkifQ.igBvkevPFLqrX6cxpgNH6uAbTL0TIvRL9Lhr9Ytfks4' \ 

-H 'client: mC7u212kTMnjlqfVep4wXLN5mzg6M0bOimuMF1aP' \ 

-H 'content-type: application/json' \ 

-b 'private_content_version=b8237f2effac6044ec7631d61f058d7e; refreshToken=UVFDVUJBSkw3U28xVlhhbFBqVmZHdmIzb0dkMVlC; bearerToken=SjlRSGFNZ1FrNlNvZ09kRE8xOGxhRzhNeDdkM1Jp; 

initial_domain=c3RhZ2luZy5yeXNlLnRvZGF5; 

jwt_token=ZXlKaGJHY2lPaUpJVXpJMU5pSXNJblI1Y0NJNklrcFhWQ0o5LmV5SjFjMlZ5WDJsa0lqb3hOVFV3 TENKamJHbGxiblJmZEhsd1pTSTZJbkIxWW14cFl5SXNJbVY0Y0dseWVWOTBhVzFsSWpvaU1qQXlOaTB4T WkweU5DQXdPVG8wTWpvME9DNDBOalUzTkRJck1EQTZNREFpTENKcWRHa2lPaUpLT1ZGSVlVMW5VV3 MyVTI5blQyUkVUekU0YkdGSE9FMTROMlF6VW1raWZRLmlnQnZrZXZQRkxxclg2Y3hwZ05INnVBYlRMMFR JdlJMOUxocjlZdGZrczQ=' \ 

-H 'disable-log: true' \ 

-H 'organisation: 1193' \ 

-H 'origin: https://staging.ryse.today' \ 

-H 'priority: u=1, i' \ 

-H 'referer: https://staging.ryse.today/admin/screen/187/Orders' \ 

-H 'sec-ch-ua: "Not=A?Brand";v="99", "Google Chrome";v="151", "Chromium";v="151"' \ 

- -H 'sec-ch-ua-mobile: ?0' \ 

- -H 'sec-ch-ua-platform: "Linux"' \ 

- -H 'sec-fetch-dest: empty' \ 

-H 'sec-fetch-mode: cors' \ 

52 / 66 

-H 'sec-fetch-site: same-origin' \ 

-H 'user-agent: Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/151.0.0.0 Safari/537.36' \ 

--data-raw '{"data":{"page_size":20,"page":1,"user_pk":null},"domain":"newhotelpen"}' 

curl --url 'https://staging.ryse.today/konect/v1/connectors/sync/product_get/' \ 

-H 'accept: application/json' \ 

-H 'accept-language: en-US,en;q=0.9' \ 

-H 'authorization: Token 

eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjoxNTUwLCJjbGllbnRfdHlwZSI6InB1YmxpYyIsImV4c GlyeV90aW1lIjoiMjAyNi0xMi0yNCAwOTo0Mjo0OC40NjU3NDIrMDA6MDAiLCJqdGkiOiJKOVFIYU1nUWs2 U29nT2RETzE4bGFHOE14N2QzUmkifQ.igBvkevPFLqrX6cxpgNH6uAbTL0TIvRL9Lhr9Ytfks4' \ 

-H 'client: mC7u212kTMnjlqfVep4wXLN5mzg6M0bOimuMF1aP' \ 

-H 'content-type: application/json' \ 

-b 'private_content_version=b8237f2effac6044ec7631d61f058d7e; refreshToken=UVFDVUJBSkw3U28xVlhhbFBqVmZHdmIzb0dkMVlC; bearerToken=SjlRSGFNZ1FrNlNvZ09kRE8xOGxhRzhNeDdkM1Jp; initial_domain=c3RhZ2luZy5yeXNlLnRvZGF5; 

jwt_token=ZXlKaGJHY2lPaUpJVXpJMU5pSXNJblI1Y0NJNklrcFhWQ0o5LmV5SjFjMlZ5WDJsa0lqb3hOVFV3 TENKamJHbGxiblJmZEhsd1pTSTZJbkIxWW14cFl5SXNJbVY0Y0dseWVWOTBhVzFsSWpvaU1qQXlOaTB4T WkweU5DQXdPVG8wTWpvME9DNDBOalUzTkRJck1EQTZNREFpTENKcWRHa2lPaUpLT1ZGSVlVMW5VV3 MyVTI5blQyUkVUekU0YkdGSE9FMTROMlF6VW1raWZRLmlnQnZrZXZQRkxxclg2Y3hwZ05INnVBYlRMMFR JdlJMOUxocjlZdGZrczQ=' \ 

-H 'disable-log: true' \ 

-H 'organisation: 1193' \ 

-H 'origin: https://staging.ryse.today' \ 

-H 'priority: u=1, i' \ 

-H 'referer: https://staging.ryse.today/admin/screen/187/Orders' \ 

-H 'sec-ch-ua: "Not=A?Brand";v="99", "Google Chrome";v="151", "Chromium";v="151"' \ 

-H 'sec-ch-ua-mobile: ?0' \ 

-H 'sec-ch-ua-platform: "Linux"' \ 

- -H 'sec-fetch-dest: empty' \ 

53 / 66 

-H 'sec-fetch-mode: cors' \ 

- -H 'sec-fetch-site: same-origin' \ 

-H 'user-agent: Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/151.0.0.0 Safari/537.36' \ 

--data-raw '{"page":1,"page_size":20,"domain":"newhotelpen"}' 

curl --url 'https://staging.ryse.today/konect/v1/connectors/sync/Cart_create_customer_details/' \ 

- -H 'accept: application/json' \ 

-H 'accept-language: en-US,en;q=0.9' \ 

-H 'authorization: Token 

eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjoxNTUwLCJjbGllbnRfdHlwZSI6InB1YmxpYyIsImV4c GlyeV90aW1lIjoiMjAyNi0xMi0yNCAwOTo0Mjo0OC40NjU3NDIrMDA6MDAiLCJqdGkiOiJKOVFIYU1nUWs2 U29nT2RETzE4bGFHOE14N2QzUmkifQ.igBvkevPFLqrX6cxpgNH6uAbTL0TIvRL9Lhr9Ytfks4' \ 

-H 'client: mC7u212kTMnjlqfVep4wXLN5mzg6M0bOimuMF1aP' \ 

-H 'content-type: application/json' \ 

-b 'private_content_version=b8237f2effac6044ec7631d61f058d7e; refreshToken=UVFDVUJBSkw3U28xVlhhbFBqVmZHdmIzb0dkMVlC; bearerToken=SjlRSGFNZ1FrNlNvZ09kRE8xOGxhRzhNeDdkM1Jp; initial_domain=c3RhZ2luZy5yeXNlLnRvZGF5; 

jwt_token=ZXlKaGJHY2lPaUpJVXpJMU5pSXNJblI1Y0NJNklrcFhWQ0o5LmV5SjFjMlZ5WDJsa0lqb3hOVFV3 TENKamJHbGxiblJmZEhsd1pTSTZJbkIxWW14cFl5SXNJbVY0Y0dseWVWOTBhVzFsSWpvaU1qQXlOaTB4T WkweU5DQXdPVG8wTWpvME9DNDBOalUzTkRJck1EQTZNREFpTENKcWRHa2lPaUpLT1ZGSVlVMW5VV3 MyVTI5blQyUkVUekU0YkdGSE9FMTROMlF6VW1raWZRLmlnQnZrZXZQRkxxclg2Y3hwZ05INnVBYlRMMFR JdlJMOUxocjlZdGZrczQ=' \ 

-H 'disable-log: true' \ 

- -H 'organisation: 1193' \ 

- -H 'origin: https://staging.ryse.today' \ 

- -H 'priority: u=1, i' \ 

- -H 'referer: https://staging.ryse.today/admin/screen/187/Orders' \ 

-H 'sec-ch-ua: "Not=A?Brand";v="99", "Google Chrome";v="151", "Chromium";v="151"' \ 

- -H 'sec-ch-ua-mobile: ?0' \ 

- -H 'sec-ch-ua-platform: "Linux"' \ 

54 / 66 

-H 'sec-fetch-dest: empty' \ 

-H 'sec-fetch-mode: cors' \ 

-H 'sec-fetch-site: same-origin' \ 

-H 'user-agent: Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/151.0.0.0 Safari/537.36' \ 

--data-raw 

'{"organisation":null,"customer_id":784,"is_complimentary":false,"domain":"newhotelpen"}' 

curl --url 'https://staging.ryse.today/konect/v1/connectors/sync/Cart_create_new/' \ 

-H 'accept: application/json' \ 

-H 'accept-language: en-US,en;q=0.9' \ 

-H 'authorization: Token 

eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjoxNTUwLCJjbGllbnRfdHlwZSI6InB1YmxpYyIsImV4c GlyeV90aW1lIjoiMjAyNi0xMi0yNCAwOTo0Mjo0OC40NjU3NDIrMDA6MDAiLCJqdGkiOiJKOVFIYU1nUWs2 U29nT2RETzE4bGFHOE14N2QzUmkifQ.igBvkevPFLqrX6cxpgNH6uAbTL0TIvRL9Lhr9Ytfks4' \ 

-H 'client: mC7u212kTMnjlqfVep4wXLN5mzg6M0bOimuMF1aP' \ 

-H 'content-type: application/json' \ 

-b 'private_content_version=b8237f2effac6044ec7631d61f058d7e; refreshToken=UVFDVUJBSkw3U28xVlhhbFBqVmZHdmIzb0dkMVlC; bearerToken=SjlRSGFNZ1FrNlNvZ09kRE8xOGxhRzhNeDdkM1Jp; initial_domain=c3RhZ2luZy5yeXNlLnRvZGF5; 

jwt_token=ZXlKaGJHY2lPaUpJVXpJMU5pSXNJblI1Y0NJNklrcFhWQ0o5LmV5SjFjMlZ5WDJsa0lqb3hOVFV3 TENKamJHbGxiblJmZEhsd1pTSTZJbkIxWW14cFl5SXNJbVY0Y0dseWVWOTBhVzFsSWpvaU1qQXlOaTB4T WkweU5DQXdPVG8wTWpvME9DNDBOalUzTkRJck1EQTZNREFpTENKcWRHa2lPaUpLT1ZGSVlVMW5VV3 MyVTI5blQyUkVUekU0YkdGSE9FMTROMlF6VW1raWZRLmlnQnZrZXZQRkxxclg2Y3hwZ05INnVBYlRMMFR JdlJMOUxocjlZdGZrczQ=' \ 

-H 'disable-log: true' \ 

-H 'organisation: 1193' \ 

-H 'origin: https://staging.ryse.today' \ 

-H 'priority: u=1, i' \ 

-H 'referer: https://staging.ryse.today/admin/screen/187/Orders' \ 

-H 'sec-ch-ua: "Not=A?Brand";v="99", "Google Chrome";v="151", "Chromium";v="151"' \ 

-H 'sec-ch-ua-mobile: ?0' \ 

55 / 66 

-H 'sec-ch-ua-platform: "Linux"' \ 

-H 'sec-fetch-dest: empty' \ 

-H 'sec-fetch-mode: cors' \ 

-H 'sec-fetch-site: same-origin' \ 

-H 'user-agent: Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/151.0.0.0 Safari/537.36' \ 

--data-raw 

'{"organisation":null,"customer_id":784,"is_complimentary":false,"domain":"newhotelpen"}' 

curl --url 'https://staging.ryse.today/sl-api/process/webapi_handler/customer-orderlist' \ 

- -H 'accept: application/json' \ 

-H 'accept-language: en-US,en;q=0.9' \ 

-H 'authorization: Token 

eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjoxNTUwLCJjbGllbnRfdHlwZSI6InB1YmxpYyIsImV4c GlyeV90aW1lIjoiMjAyNi0xMi0yNCAwOTo0Mjo0OC40NjU3NDIrMDA6MDAiLCJqdGkiOiJKOVFIYU1nUWs2 U29nT2RETzE4bGFHOE14N2QzUmkifQ.igBvkevPFLqrX6cxpgNH6uAbTL0TIvRL9Lhr9Ytfks4' \ 

-H 'client: mC7u212kTMnjlqfVep4wXLN5mzg6M0bOimuMF1aP' \ 

-H 'content-type: application/json' \ 

-b 'private_content_version=b8237f2effac6044ec7631d61f058d7e; refreshToken=UVFDVUJBSkw3U28xVlhhbFBqVmZHdmIzb0dkMVlC; bearerToken=SjlRSGFNZ1FrNlNvZ09kRE8xOGxhRzhNeDdkM1Jp; initial_domain=c3RhZ2luZy5yeXNlLnRvZGF5; 

jwt_token=ZXlKaGJHY2lPaUpJVXpJMU5pSXNJblI1Y0NJNklrcFhWQ0o5LmV5SjFjMlZ5WDJsa0lqb3hOVFV3 TENKamJHbGxiblJmZEhsd1pTSTZJbkIxWW14cFl5SXNJbVY0Y0dseWVWOTBhVzFsSWpvaU1qQXlOaTB4T WkweU5DQXdPVG8wTWpvME9DNDBOalUzTkRJck1EQTZNREFpTENKcWRHa2lPaUpLT1ZGSVlVMW5VV3 MyVTI5blQyUkVUekU0YkdGSE9FMTROMlF6VW1raWZRLmlnQnZrZXZQRkxxclg2Y3hwZ05INnVBYlRMMFR JdlJMOUxocjlZdGZrczQ=' \ 

-H 'disable-log: true' \ 

-H 'organisation: 1193' \ 

- -H 'origin: https://staging.ryse.today' \ 

- -H 'priority: u=1, i' \ 

- -H 'referer: https://staging.ryse.today/admin/screen/187/Orders' \ 

56 / 66 

-H 'sec-ch-ua: "Not=A?Brand";v="99", "Google Chrome";v="151", "Chromium";v="151"' \ 

-H 'sec-ch-ua-mobile: ?0' \ 

-H 'sec-ch-ua-platform: "Linux"' \ 

-H 'sec-fetch-dest: empty' \ 

-H 'sec-fetch-mode: cors' \ 

-H 'sec-fetch-site: same-origin' \ 

-H 'user-agent: Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/151.0.0.0 Safari/537.36' \ 

--data-raw 

'{"data":{"page_size":20,"page":1,"user_pk":null,"search":"<customer-email@example.com>"},"do main":"newhotelpen"}' 

curl --url 'https://staging.ryse.today/konect/v1/connectors/sync/update-recpient-details/' \ 

-H 'accept: application/json' \ 

-H 'accept-language: en-US,en;q=0.9' \ 

-H 'authorization: Token 

eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjoxNTUwLCJjbGllbnRfdHlwZSI6InB1YmxpYyIsImV4c GlyeV90aW1lIjoiMjAyNi0xMi0yNCAwOTo0Mjo0OC40NjU3NDIrMDA6MDAiLCJqdGkiOiJKOVFIYU1nUWs2 U29nT2RETzE4bGFHOE14N2QzUmkifQ.igBvkevPFLqrX6cxpgNH6uAbTL0TIvRL9Lhr9Ytfks4' \ 

-H 'client: mC7u212kTMnjlqfVep4wXLN5mzg6M0bOimuMF1aP' \ 

-H 'content-type: application/json' \ 

-b 'private_content_version=b8237f2effac6044ec7631d61f058d7e; refreshToken=UVFDVUJBSkw3U28xVlhhbFBqVmZHdmIzb0dkMVlC; bearerToken=SjlRSGFNZ1FrNlNvZ09kRE8xOGxhRzhNeDdkM1Jp; initial_domain=c3RhZ2luZy5yeXNlLnRvZGF5; 

jwt_token=ZXlKaGJHY2lPaUpJVXpJMU5pSXNJblI1Y0NJNklrcFhWQ0o5LmV5SjFjMlZ5WDJsa0lqb3hOVFV3 TENKamJHbGxiblJmZEhsd1pTSTZJbkIxWW14cFl5SXNJbVY0Y0dseWVWOTBhVzFsSWpvaU1qQXlOaTB4T WkweU5DQXdPVG8wTWpvME9DNDBOalUzTkRJck1EQTZNREFpTENKcWRHa2lPaUpLT1ZGSVlVMW5VV3 MyVTI5blQyUkVUekU0YkdGSE9FMTROMlF6VW1raWZRLmlnQnZrZXZQRkxxclg2Y3hwZ05INnVBYlRMMFR JdlJMOUxocjlZdGZrczQ=' \ 

-H 'disable-log: true' \ 

-H 'organisation: 1193' \ 

-H 'origin: https://staging.ryse.today' \ 

- -H 'priority: u=1, i' \ 

57 / 66 

-H 'referer: https://staging.ryse.today/admin/screen/187/Orders' \ 

-H 'sec-ch-ua: "Not=A?Brand";v="99", "Google Chrome";v="151", "Chromium";v="151"' \ 

-H 'sec-ch-ua-mobile: ?0' \ 

-H 'sec-ch-ua-platform: "Linux"' \ 

-H 'sec-fetch-dest: empty' \ 

-H 'sec-fetch-mode: cors' \ 

-H 'sec-fetch-site: same-origin' \ 

-H 'user-agent: Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/151.0.0.0 Safari/537.36' \ 

--data-raw '{"cart_id":8828,"is_complimentary":false,"customer_name":"Mayank Jaiswal","customer_email":"<customer-email@example.com>","customer_first_name":"Mayank"," customer_last_name":"Jaiswal","cartItems":{"groups":[{"shipment_type":"digital_delivery","items":[{"it em_id":null,"sku":"varient- 

two","qty":1,"item_gifting_note":"","item_comment":"","virtual_name":"Mayank Jaiswal","virtual_email":"<customer-email@example.com>","virtual_phone":"","virtual_company": "","virtual_delivery_date":"","virtual_delivery_time":""}]}]},"billing_address":{"address_line_1":"","telep hone":null,"city":"","postal_code":"","country":"","country_id":"","country_name":"","region":"","regio n_name":"","region_id":""},"domain":"newhotelpen"}' 

curl --url 'https://staging.ryse.today/konect/v1/connectors/sync/add-customer-details-copy/' \ 

-H 'accept: application/json' \ 

-H 'accept-language: en-US,en;q=0.9' \ 

-H 'authorization: Token 

eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjoxNTUwLCJjbGllbnRfdHlwZSI6InB1YmxpYyIsImV4c GlyeV90aW1lIjoiMjAyNi0xMi0yNCAwOTo0Mjo0OC40NjU3NDIrMDA6MDAiLCJqdGkiOiJKOVFIYU1nUWs2 U29nT2RETzE4bGFHOE14N2QzUmkifQ.igBvkevPFLqrX6cxpgNH6uAbTL0TIvRL9Lhr9Ytfks4' \ 

-H 'client: mC7u212kTMnjlqfVep4wXLN5mzg6M0bOimuMF1aP' \ 

-H 'content-type: application/json' \ 

-b 'private_content_version=b8237f2effac6044ec7631d61f058d7e; refreshToken=UVFDVUJBSkw3U28xVlhhbFBqVmZHdmIzb0dkMVlC; bearerToken=SjlRSGFNZ1FrNlNvZ09kRE8xOGxhRzhNeDdkM1Jp; initial_domain=c3RhZ2luZy5yeXNlLnRvZGF5; 

jwt_token=ZXlKaGJHY2lPaUpJVXpJMU5pSXNJblI1Y0NJNklrcFhWQ0o5LmV5SjFjMlZ5WDJsa0lqb3hOVFV3 TENKamJHbGxiblJmZEhsd1pTSTZJbkIxWW14cFl5SXNJbVY0Y0dseWVWOTBhVzFsSWpvaU1qQXlOaTB4T 

58 / 66 

WkweU5DQXdPVG8wTWpvME9DNDBOalUzTkRJck1EQTZNREFpTENKcWRHa2lPaUpLT1ZGSVlVMW5VV3 MyVTI5blQyUkVUekU0YkdGSE9FMTROMlF6VW1raWZRLmlnQnZrZXZQRkxxclg2Y3hwZ05INnVBYlRMMFR JdlJMOUxocjlZdGZrczQ=' \ 

-H 'disable-log: true' \ 

-H 'organisation: 1193' \ 

-H 'origin: https://staging.ryse.today' \ 

-H 'priority: u=1, i' \ 

-H 'referer: https://staging.ryse.today/admin/screen/187/Orders' \ 

-H 'sec-ch-ua: "Not=A?Brand";v="99", "Google Chrome";v="151", "Chromium";v="151"' \ 

-H 'sec-ch-ua-mobile: ?0' \ 

-H 'sec-ch-ua-platform: "Linux"' \ 

-H 'sec-fetch-dest: empty' \ 

-H 'sec-fetch-mode: cors' \ 

-H 'sec-fetch-site: same-origin' \ 

-H 'user-agent: Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/151.0.0.0 Safari/537.36' \ 

--data-raw '{"cart_id":8828,"is_complimentary":false,"customer_name":"Mayank 

Jaiswal","customer_email":"<customer-email@example.com>","customer_first_name":"Mayank"," customer_last_name":"Jaiswal","cartItems":{"groups":[{"shipment_type":"digital_delivery","items":[{"it em_id":null,"sku":"varient- 

two","qty":1,"item_gifting_note":"","item_comment":"","virtual_name":"Mayank 

Jaiswal","virtual_email":"<customer-email@example.com>","virtual_phone":"","virtual_company": "","virtual_delivery_date":"","virtual_delivery_time":""}]}]},"billing_address":{"address_line_1":"","telep hone":null,"city":"","postal_code":"","country":"","country_id":"","country_name":"","region":"","regio n_name":"","region_id":""},"domain":"newhotelpen"}' 

curl --url 'https://staging.ryse.today/konect/v1/connectors/sync/get-cart-total/' \ 

-H 'accept: application/json' \ 

-H 'accept-language: en-US,en;q=0.9' \ 

- -H 'authorization: Token 

eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjoxNTUwLCJjbGllbnRfdHlwZSI6InB1YmxpYyIsImV4c GlyeV90aW1lIjoiMjAyNi0xMi0yNCAwOTo0Mjo0OC40NjU3NDIrMDA6MDAiLCJqdGkiOiJKOVFIYU1nUWs2 U29nT2RETzE4bGFHOE14N2QzUmkifQ.igBvkevPFLqrX6cxpgNH6uAbTL0TIvRL9Lhr9Ytfks4' \ 

59 / 66 

-H 'client: mC7u212kTMnjlqfVep4wXLN5mzg6M0bOimuMF1aP' \ 

-H 'content-type: application/json' \ 

-b 'private_content_version=b8237f2effac6044ec7631d61f058d7e; refreshToken=UVFDVUJBSkw3U28xVlhhbFBqVmZHdmIzb0dkMVlC; bearerToken=SjlRSGFNZ1FrNlNvZ09kRE8xOGxhRzhNeDdkM1Jp; initial_domain=c3RhZ2luZy5yeXNlLnRvZGF5; 

jwt_token=ZXlKaGJHY2lPaUpJVXpJMU5pSXNJblI1Y0NJNklrcFhWQ0o5LmV5SjFjMlZ5WDJsa0lqb3hOVFV3 TENKamJHbGxiblJmZEhsd1pTSTZJbkIxWW14cFl5SXNJbVY0Y0dseWVWOTBhVzFsSWpvaU1qQXlOaTB4T WkweU5DQXdPVG8wTWpvME9DNDBOalUzTkRJck1EQTZNREFpTENKcWRHa2lPaUpLT1ZGSVlVMW5VV3 MyVTI5blQyUkVUekU0YkdGSE9FMTROMlF6VW1raWZRLmlnQnZrZXZQRkxxclg2Y3hwZ05INnVBYlRMMFR JdlJMOUxocjlZdGZrczQ=' \ 

-H 'disable-log: true' \ 

-H 'organisation: 1193' \ 

-H 'origin: https://staging.ryse.today' \ 

-H 'priority: u=1, i' \ 

-H 'referer: https://staging.ryse.today/admin/screen/187/Orders' \ 

-H 'sec-ch-ua: "Not=A?Brand";v="99", "Google Chrome";v="151", "Chromium";v="151"' \ 

-H 'sec-ch-ua-mobile: ?0' \ 

-H 'sec-ch-ua-platform: "Linux"' \ 

-H 'sec-fetch-dest: empty' \ 

-H 'sec-fetch-mode: cors' \ 

-H 'sec-fetch-site: same-origin' \ 

-H 'user-agent: Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/151.0.0.0 Safari/537.36' \ 

--data-raw '{"cart_id":8828,"customer_name":"Mayank 

Jaiswal","customer_email":"<customer-email@example.com>","customer_first_name":"Mayank"," customer_last_name":"Jaiswal","domain":"newhotelpen"}' 

curl --url 'https://staging.ryse.today/konect/v1/connectors/sync/coupon-get/' \ 

-H 'accept: application/json' \ 

-H 'accept-language: en-US,en;q=0.9' \ 

60 / 66 

#### -H 'authorization: Token 

eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjoxNTUwLCJjbGllbnRfdHlwZSI6InB1YmxpYyIsImV4c GlyeV90aW1lIjoiMjAyNi0xMi0yNCAwOTo0Mjo0OC40NjU3NDIrMDA6MDAiLCJqdGkiOiJKOVFIYU1nUWs2 U29nT2RETzE4bGFHOE14N2QzUmkifQ.igBvkevPFLqrX6cxpgNH6uAbTL0TIvRL9Lhr9Ytfks4' \ 

-H 'client: mC7u212kTMnjlqfVep4wXLN5mzg6M0bOimuMF1aP' \ 

-H 'content-type: application/json' \ 

-b 'private_content_version=b8237f2effac6044ec7631d61f058d7e; refreshToken=UVFDVUJBSkw3U28xVlhhbFBqVmZHdmIzb0dkMVlC; bearerToken=SjlRSGFNZ1FrNlNvZ09kRE8xOGxhRzhNeDdkM1Jp; initial_domain=c3RhZ2luZy5yeXNlLnRvZGF5; 

jwt_token=ZXlKaGJHY2lPaUpJVXpJMU5pSXNJblI1Y0NJNklrcFhWQ0o5LmV5SjFjMlZ5WDJsa0lqb3hOVFV3 TENKamJHbGxiblJmZEhsd1pTSTZJbkIxWW14cFl5SXNJbVY0Y0dseWVWOTBhVzFsSWpvaU1qQXlOaTB4T WkweU5DQXdPVG8wTWpvME9DNDBOalUzTkRJck1EQTZNREFpTENKcWRHa2lPaUpLT1ZGSVlVMW5VV3 MyVTI5blQyUkVUekU0YkdGSE9FMTROMlF6VW1raWZRLmlnQnZrZXZQRkxxclg2Y3hwZ05INnVBYlRMMFR JdlJMOUxocjlZdGZrczQ=' \ 

-H 'disable-log: true' \ 

-H 'organisation: 1193' \ 

-H 'origin: https://staging.ryse.today' \ 

-H 'priority: u=1, i' \ 

-H 'referer: https://staging.ryse.today/admin/screen/187/Orders' \ 

-H 'sec-ch-ua: "Not=A?Brand";v="99", "Google Chrome";v="151", "Chromium";v="151"' \ 

-H 'sec-ch-ua-mobile: ?0' \ 

-H 'sec-ch-ua-platform: "Linux"' \ 

-H 'sec-fetch-dest: empty' \ 

-H 'sec-fetch-mode: cors' \ 

-H 'sec-fetch-site: same-origin' \ 

-H 'user-agent: Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/151.0.0.0 Safari/537.36' \ 

--data-raw '{"coupon":"775575284820","organisation":null,"domain":"newhotelpen"}' 

curl --url 'https://staging.ryse.today/konect/v1/connectors/sync/presubmit-validation-order/' \ 

-H 'accept: application/json' \ 

-H 'accept-language: en-US,en;q=0.9' \ 

61 / 66 

#### -H 'authorization: Token 

eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjoxNTUwLCJjbGllbnRfdHlwZSI6InB1YmxpYyIsImV4c GlyeV90aW1lIjoiMjAyNi0xMi0yNCAwOTo0Mjo0OC40NjU3NDIrMDA6MDAiLCJqdGkiOiJKOVFIYU1nUWs2 U29nT2RETzE4bGFHOE14N2QzUmkifQ.igBvkevPFLqrX6cxpgNH6uAbTL0TIvRL9Lhr9Ytfks4' \ 

-H 'client: mC7u212kTMnjlqfVep4wXLN5mzg6M0bOimuMF1aP' \ 

-H 'content-type: application/json' \ 

-b 'private_content_version=b8237f2effac6044ec7631d61f058d7e; refreshToken=UVFDVUJBSkw3U28xVlhhbFBqVmZHdmIzb0dkMVlC; bearerToken=SjlRSGFNZ1FrNlNvZ09kRE8xOGxhRzhNeDdkM1Jp; initial_domain=c3RhZ2luZy5yeXNlLnRvZGF5; 

jwt_token=ZXlKaGJHY2lPaUpJVXpJMU5pSXNJblI1Y0NJNklrcFhWQ0o5LmV5SjFjMlZ5WDJsa0lqb3hOVFV3 TENKamJHbGxiblJmZEhsd1pTSTZJbkIxWW14cFl5SXNJbVY0Y0dseWVWOTBhVzFsSWpvaU1qQXlOaTB4T WkweU5DQXdPVG8wTWpvME9DNDBOalUzTkRJck1EQTZNREFpTENKcWRHa2lPaUpLT1ZGSVlVMW5VV3 MyVTI5blQyUkVUekU0YkdGSE9FMTROMlF6VW1raWZRLmlnQnZrZXZQRkxxclg2Y3hwZ05INnVBYlRMMFR JdlJMOUxocjlZdGZrczQ=' \ 

-H 'disable-log: true' \ 

-H 'organisation: 1193' \ 

-H 'origin: https://staging.ryse.today' \ 

-H 'priority: u=1, i' \ 

-H 'referer: https://staging.ryse.today/admin/screen/187/Orders' \ 

-H 'sec-ch-ua: "Not=A?Brand";v="99", "Google Chrome";v="151", "Chromium";v="151"' \ 

-H 'sec-ch-ua-mobile: ?0' \ 

-H 'sec-ch-ua-platform: "Linux"' \ 

-H 'sec-fetch-dest: empty' \ 

-H 'sec-fetch-mode: cors' \ 

-H 'sec-fetch-site: same-origin' \ 

-H 'user-agent: Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/151.0.0.0 Safari/537.36' \ 

--data-raw 

'{"voucher_code":"775575284820","values":150,"coupon_id":13541,"voucher_amount":"150","service_ charge":"7.5","domain":"newhotelpen"}' 

curl --url 'https://staging.ryse.today/sl-api/process/webapi_handler/apply-voucher' \ 

-H 'accept: application/json' \ 

62 / 66 

-H 'accept-language: en-US,en;q=0.9' \ 

-H 'authorization: Token 

eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjoxNTUwLCJjbGllbnRfdHlwZSI6InB1YmxpYyIsImV4c GlyeV90aW1lIjoiMjAyNi0xMi0yNCAwOTo0Mjo0OC40NjU3NDIrMDA6MDAiLCJqdGkiOiJKOVFIYU1nUWs2 U29nT2RETzE4bGFHOE14N2QzUmkifQ.igBvkevPFLqrX6cxpgNH6uAbTL0TIvRL9Lhr9Ytfks4' \ 

-H 'client: mC7u212kTMnjlqfVep4wXLN5mzg6M0bOimuMF1aP' \ 

-H 'content-type: application/json' \ 

-b 'private_content_version=b8237f2effac6044ec7631d61f058d7e; refreshToken=UVFDVUJBSkw3U28xVlhhbFBqVmZHdmIzb0dkMVlC; bearerToken=SjlRSGFNZ1FrNlNvZ09kRE8xOGxhRzhNeDdkM1Jp; initial_domain=c3RhZ2luZy5yeXNlLnRvZGF5; 

jwt_token=ZXlKaGJHY2lPaUpJVXpJMU5pSXNJblI1Y0NJNklrcFhWQ0o5LmV5SjFjMlZ5WDJsa0lqb3hOVFV3 TENKamJHbGxiblJmZEhsd1pTSTZJbkIxWW14cFl5SXNJbVY0Y0dseWVWOTBhVzFsSWpvaU1qQXlOaTB4T WkweU5DQXdPVG8wTWpvME9DNDBOalUzTkRJck1EQTZNREFpTENKcWRHa2lPaUpLT1ZGSVlVMW5VV3 MyVTI5blQyUkVUekU0YkdGSE9FMTROMlF6VW1raWZRLmlnQnZrZXZQRkxxclg2Y3hwZ05INnVBYlRMMFR JdlJMOUxocjlZdGZrczQ=' \ 

-H 'disable-log: true' \ 

-H 'organisation: 1193' \ 

-H 'origin: https://staging.ryse.today' \ 

-H 'priority: u=1, i' \ 

-H 'referer: https://staging.ryse.today/admin/screen/187/Orders' \ 

-H 'sec-ch-ua: "Not=A?Brand";v="99", "Google Chrome";v="151", "Chromium";v="151"' \ 

-H 'sec-ch-ua-mobile: ?0' \ 

-H 'sec-ch-ua-platform: "Linux"' \ 

-H 'sec-fetch-dest: empty' \ 

-H 'sec-fetch-mode: cors' \ 

-H 'sec-fetch-site: same-origin' \ 

-H 'user-agent: Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/151.0.0.0 Safari/537.36' \ 

--data-raw 

'{"payment_mode":"voucher","total_amount":"150","grand_total":"171.68","subtotal":"150","cart_id": 8828,"organisation":null,"is_complimentary":false,"is_multiple_recipient":false,"customer_name":"May ank 

Jaiswal","customer_email":"<customer-email@example.com>","customer_first_name":"Mayank"," customer_last_name":"Jaiswal","quote_id":"8828","customer_id":784,"store_id":1,"payment_method": 

63 / 66 

"free","coupon_code":null,"is_multi_recipient":true,"billing_address":{"address_line_1":"","telephone": null,"city":"","postal_code":"","country":"","country_id":"","country_name":"","region":"","region_nam e":"","region_id":""},"orders":[{"customer_id":null,"shipping_method":"customshipping_customshippin g","custom_data":{"gifting_note":"","internal_note":"","delivery_date":"","delivery_time":"","delivery_ address":""},"items":[{"sku":"varient- 

two","qty":1,"gifting_note":"","internal_note":"","shipment":{"shipping_method":"customshipping_cust omshipping","delivery_date":"","delivery_time":"","delivery_address":"","address_line_1":"","address_l ine_2":"","city":"","state":"","state_name":"","street":[],"region_id":"","postal_code":"","country":"","c ountry_id":"","country_name":"","company_name":"","recipient_name":"Mayank Jaiswal","recipient_email":"<customer-email@example.com>","recipient_phone":"","gift_note":"", "internal_note":""},"recipient":{"firstname":"Mayank","lastname":"Jaiswal","email":"<customer-email@example.com>","telephone":"0000000000","company":"","street":[],"city":"","region":"","region_ id":"","postcode":"","country_id":"IN"}}]}],"service_charge":"7.5","voucher_code":"775575284820","co upon_id":13541,"voucher_amount":"150","domain":"newhotelpen"}' 

curl --url 'https://staging.ryse.today/konect/v1/connectors/sync/get-cart-total/' \ 

-H 'accept: application/json' \ 

-H 'accept-language: en-US,en;q=0.9' \ 

-H 'authorization: Token eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjoxNTUwLCJjbGllbnRfdHlwZSI6InB1YmxpYyIsImV4c GlyeV90aW1lIjoiMjAyNi0xMi0yNCAwOTo0Mjo0OC40NjU3NDIrMDA6MDAiLCJqdGkiOiJKOVFIYU1nUWs2 U29nT2RETzE4bGFHOE14N2QzUmkifQ.igBvkevPFLqrX6cxpgNH6uAbTL0TIvRL9Lhr9Ytfks4' \ 

-H 'client: mC7u212kTMnjlqfVep4wXLN5mzg6M0bOimuMF1aP' \ 

-H 'content-type: application/json' \ 

-b 'private_content_version=b8237f2effac6044ec7631d61f058d7e; refreshToken=UVFDVUJBSkw3U28xVlhhbFBqVmZHdmIzb0dkMVlC; bearerToken=SjlRSGFNZ1FrNlNvZ09kRE8xOGxhRzhNeDdkM1Jp; initial_domain=c3RhZ2luZy5yeXNlLnRvZGF5; 

jwt_token=ZXlKaGJHY2lPaUpJVXpJMU5pSXNJblI1Y0NJNklrcFhWQ0o5LmV5SjFjMlZ5WDJsa0lqb3hOVFV3 TENKamJHbGxiblJmZEhsd1pTSTZJbkIxWW14cFl5SXNJbVY0Y0dseWVWOTBhVzFsSWpvaU1qQXlOaTB4T WkweU5DQXdPVG8wTWpvME9DNDBOalUzTkRJck1EQTZNREFpTENKcWRHa2lPaUpLT1ZGSVlVMW5VV3 MyVTI5blQyUkVUekU0YkdGSE9FMTROMlF6VW1raWZRLmlnQnZrZXZQRkxxclg2Y3hwZ05INnVBYlRMMFR JdlJMOUxocjlZdGZrczQ=' \ 

-H 'disable-log: true' \ 

-H 'organisation: 1193' \ 

- -H 'origin: https://staging.ryse.today' \ 

64 / 66 

-H 'priority: u=1, i' \ 

-H 'referer: https://staging.ryse.today/admin/screen/187/Orders' \ 

-H 'sec-ch-ua: "Not=A?Brand";v="99", "Google Chrome";v="151", "Chromium";v="151"' \ 

-H 'sec-ch-ua-mobile: ?0' \ 

-H 'sec-ch-ua-platform: "Linux"' \ 

-H 'sec-fetch-dest: empty' \ 

-H 'sec-fetch-mode: cors' \ 

-H 'sec-fetch-site: same-origin' \ 

-H 'user-agent: Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/151.0.0.0 Safari/537.36' \ 

--data-raw '{"cart_id":8828,"customer_name":"Mayank 

Jaiswal","customer_email":"<customer-email@example.com>","customer_first_name":"Mayank"," customer_last_name":"Jaiswal","domain":"newhotelpen"}' 

curl --url 'https://staging.ryse.today/konect/v1/connectors/sync/get-payment-new/' \ 

- -H 'accept: application/json' \ 

-H 'accept-language: en-US,en;q=0.9' \ 

-H 'authorization: Token 

eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VyX2lkIjoxNTUwLCJjbGllbnRfdHlwZSI6InB1YmxpYyIsImV4c GlyeV90aW1lIjoiMjAyNi0xMi0yNCAwOTo0Mjo0OC40NjU3NDIrMDA6MDAiLCJqdGkiOiJKOVFIYU1nUWs2 U29nT2RETzE4bGFHOE14N2QzUmkifQ.igBvkevPFLqrX6cxpgNH6uAbTL0TIvRL9Lhr9Ytfks4' \ 

- -H 'client: mC7u212kTMnjlqfVep4wXLN5mzg6M0bOimuMF1aP' \ 

- -H 'content-type: application/json' \ 

-b 'private_content_version=b8237f2effac6044ec7631d61f058d7e; refreshToken=UVFDVUJBSkw3U28xVlhhbFBqVmZHdmIzb0dkMVlC; bearerToken=SjlRSGFNZ1FrNlNvZ09kRE8xOGxhRzhNeDdkM1Jp; initial_domain=c3RhZ2luZy5yeXNlLnRvZGF5; 

jwt_token=ZXlKaGJHY2lPaUpJVXpJMU5pSXNJblI1Y0NJNklrcFhWQ0o5LmV5SjFjMlZ5WDJsa0lqb3hOVFV3 TENKamJHbGxiblJmZEhsd1pTSTZJbkIxWW14cFl5SXNJbVY0Y0dseWVWOTBhVzFsSWpvaU1qQXlOaTB4T WkweU5DQXdPVG8wTWpvME9DNDBOalUzTkRJck1EQTZNREFpTENKcWRHa2lPaUpLT1ZGSVlVMW5VV3 MyVTI5blQyUkVUekU0YkdGSE9FMTROMlF6VW1raWZRLmlnQnZrZXZQRkxxclg2Y3hwZ05INnVBYlRMMFR JdlJMOUxocjlZdGZrczQ=' \ 

- -H 'disable-log: true' \ 

65 / 66 

-H 'organisation: 1193' \ 

-H 'origin: https://staging.ryse.today' \ 

-H 'priority: u=1, i' \ 

-H 'referer: https://staging.ryse.today/admin/screen/187/Orders' \ 

-H 'sec-ch-ua: "Not=A?Brand";v="99", "Google Chrome";v="151", "Chromium";v="151"' \ 

-H 'sec-ch-ua-mobile: ?0' \ 

-H 'sec-ch-ua-platform: "Linux"' \ 

-H 'sec-fetch-dest: empty' \ 

-H 'sec-fetch-mode: cors' \ 

-H 'sec-fetch-site: same-origin' \ 

-H 'user-agent: Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/151.0.0.0 Safari/537.36' \ 

--data-raw 

'{"amount":"21.68","cartId":8828,"cart_id":8828,"subtotal":"150","coupon_id":null,"grand_total":"21.6 8","orderPayload":[{"issue_type":"standard"}],"organisation":"","payment_mode":"cash","total_amoun t":"150","voucher_code":null,"customer_name":"Mayank Jaiswal","customer_email":"<customer-email@example.com>","voucher_amount":null,"is_compli mentary":false,"complementary_code":"100 percent discount 572","complimentary_reason":null,"domain":"newhotelpen"}' 

66 / 66 



---

## 5. Automation Script (`create_products.py`)

A Python script (`create_products.py`) automates creating Single Price products with and without service charge.

### 5.1 Global Settings

Global configuration constants (overridable via environment variables or CLI flags) are defined at the top of `create_products.py`:

| Constant | Env Variable | Purpose |
|---|---|---|
| `ORIGIN` | `RYSE_ORIGIN` | Base URL and `origin` / `referer` header (e.g., `https://staging.ryse.today`) |
| `ORGANISATION_ID` | `RYSE_ORG_ID` | Sent in both the `organisation` request header and `organisation_id` payload |
| `USER_PK` | `RYSE_USER_PK` | User primary key (`user_pk`) |
| `AUTH_TOKEN` | `RYSE_AUTH_TOKEN` | Bearer/Token value for `authorization: Token <AUTH_TOKEN>` |
| `CLIENT_ID` | `RYSE_CLIENT_ID` | `client` header value |
| `COOKIES` | `RYSE_COOKIES` | Session `cookie` header string |

### 5.2 Dynamic Outlet and Category Resolution

Because each organisation has its own outlet and category IDs, `create_products.py` does **not** hardcode `open_value_category` or outlets. Before creating products, it calls:

1. `POST /api/v1/fetch-outlets/` with `{"data":{"search":"","page_size":999,"page":1,"is_active":true},"signal":{}}` to fetch active outlets for `ORGANISATION_ID`.
2. `POST /konect/v1/connectors/sync/Get-outletss-categorys/` with `{"data":{"search":"","page_size":999,"page":1,"is_active":true},"signal":{}}` to fetch active categories for `ORGANISATION_ID`.

From the returned categories:
- **Without service charge**: Selects the category whose name contains `"open value"` (case-insensitive) and sets `"service_charge": false`.
- **With service charge**: Selects a non–Open Value category and sets `"service_charge": true`.

### 5.3 Usage

```powershell
# Inspect fetched outlets and categories for the configured organisation
python create_products.py --list-options

# Preview payloads without creating products
python create_products.py --dry-run

# Create both products (with and without service charge)
python create_products.py
```

### 5.4 Verified Run Findings (Organisation `1201`)

Running `create_products.py` against `https://staging.ryse.today` for `organisation: 1201` (`user_pk: 16`) produced:

- **Dynamic Resolution**:
  - `POST /api/v1/fetch-outlets/` resolved outlet `{"pk": 960, "category_name": "Cello H2O"}`.
  - `POST /konect/v1/connectors/sync/Get-outletss-categorys/` resolved:
    - Service category: `{"pk": 3232, "name": "Spa and Wellness"}`
    - Monetary (Open Value) category: `{"pk": 3233, "name": "Open Value Vouchers"}`
- **Product Creation (`POST /konect/v1/connectors/sync/add-voucher-config/`)**:
  - **With Service Charge** (`Spa and Wellness`, `service_charge: true`): `HTTP 201` -> `{"pk": 4489}`
  - **Without Service Charge** (`Open Value Vouchers`, `service_charge: false`): `HTTP 201` -> `{"pk": 4490}`
- **Headers Note**: `authorization`, `organisation`, `origin`, `content-type`, `accept`, and `cookie` are sufficient; `client` and `referer` were not required for these three endpoints.

---

## 6. Workspace Structure & Metrics Log Watching

The workspace is organised into:
- `FlowMdFile/` — Documentation (`RYSE_Product_Module_Voucher_Creation.md`, `RYSE_Metrics_Log_Watching_Guide.md`)
- `FlowPdfFile/` — Source PDFs
- `RyseWorkingScripts/` — Separate flow scripts:
  - `create_products.py` — Product creation (with and without service charge)
  - `watch_logs.py` — Konect log watcher and correlator via `/metrics/`
- `venv/` — Python virtual environment

For full details on watching and correlating `konect` logs by `LogStreamName` and `ALL DESTINATIONS`, see `FlowMdFile/RYSE_Metrics_Log_Watching_Guide.md`.

### 6.1 Voucher Creation Script (`RyseWorkingScripts/create_vouchers.py`) & Async `source` Findings

- `create_vouchers.py` creates Single Price Digital vouchers (`type: "Voucher"`, `voucher_type: "Digital"`, `is_virtual_delivery_available: true`, `eligible_properties_ids: ""`, `expiry_type: "No End Date"`, no `quantity`) with and without service charge, and automatically calls `watch_for_sku(...)` after each creation.
- **Verified Voucher Run (`org: 1201`)**:
  - `voucher-with-sc-1798270556` (`Spa and Wellness`, `service_charge: true`): `HTTP 201 {"message": "Success"}`
  - `voucher-no-sc-1798270556` (`Open Value Vouchers`, `service_charge: false`): `HTTP 201 {"message": "Success"}`
- **How `konect` splits to `source` for Vouchers**:
  - The synchronous `add-voucher-config/` call runs in `konect`, while the downstream voucher steps (`SaleRule Create` → `product entity post data` → `infinite stock` via `/sl-api/process/webapi_handler/infinite-stock`) execute asynchronously in the **`source`** Lambda log group ~5–12 seconds later.
  - Because of this async delay, `watch_for_sku()` polls across `konect`, `source`, and `sync` over multiple attempts so both synchronous and asynchronous streams are captured.

---

## 7. System Architecture & Customer Creation

### 7.1 Two-System Architecture
RYSE operates across two systems kept in sync by **Konect** connectors and APIs:
1. **RYSE Admin** — built on **GraniteStack** (`/admin/...`, `/api/v1/...`).
2. **E-commerce Logic** — built on **Magento** (`/rest/{store}/V1/...`).
3. **Sync Layer** — **Konect** (`/konect/v1/connectors/sync/...` and `/sl-api/process/webapi_handler/...`) orchestrates data between GraniteStack and Magento.

### 7.2 Create Customer (`POST /konect/v1/connectors/sync/create-customer/`)

```json
{
  "pk": "",
  "first_name": "Arun Test",
  "last_name": "",
  "email": "<customer-email@example.com>",
  "phone_number": null,
  "search": {},
  "organisation_id": null,
  "user_pk": null,
  "domain": "celloh2o"
}
```

- Routes to Magento `POST /rest/V1/customers/`.
- If the email already exists on the associated website, Magento returns `400`: `"A customer with the same email address already exists in an associated website."`

---

## 8. Complimentary Voucher Order Flow

Complimentary orders apply **only to vouchers** and use a dedicated 2-step flow (no `customer_id` lookup, `get-cart-total/`, or `get-payment-new/` needed):

1. **Create Complimentary Cart**: `POST /konect/v1/connectors/sync/Cart_create_for_complimentary_order/`
   ```json
   {
     "organisation": null,
     "customer_id": null,
     "is_complimentary": true,
     "domain": "celloh2o"
   }
   ```
   Returns `cart_id`.

2. **Submit Complimentary Order**: `POST /sl-api/process/webapi_handler/complimentary_order_api`
   ```json
   {
     "cart_id": 9218,
     "is_complimentary": true,
     "customer_name": "Arunnn test",
     "customer_email": "<customer-email@example.com>",
     "customer_first_name": "Arunnn test",
     "customer_last_name": "",
     "cartItems": {
       "groups": [
         {
           "shipment_type": "digital_delivery",
           "items": [
             {
               "item_id": null,
               "sku": "voucher-cash-1798273432",
               "qty": 1,
               "item_gifting_note": "",
               "item_comment": "",
               "virtual_name": "Arun",
               "virtual_email": "<customer-email@example.com>",
               "virtual_phone": "",
               "virtual_company": "",
               "virtual_delivery_date": "",
               "virtual_delivery_time": ""
             }
           ]
         }
       ]
     },
     "billing_address": {
       "address_line_1": "",
       "telephone": null,
       "city": "",
       "postal_code": "",
       "country": "",
       "country_id": "",
       "country_name": "",
       "region": "",
       "region_name": "",
       "region_id": ""
     },
     "complimentary_reason": "testing one checking",
     "first_name": "Arunnn test",
     "email": "<customer-email@example.com>",
     "domain": "celloh2o"
   }
   ```
