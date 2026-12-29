# API Documentation

API documentation offering detailed instructions, endpoints, and examples for effective integration and usage.

Version 1.0.0, OpenAPI 3.0.0. 492 paths, 554 endpoints, 21 groups.

## Conventions

- **Base URL:** the source file leaves it blank. The docs request supplied on 2026-12-26 uses the staging host `https://staging.ryse.today`. See [Calling the API](#calling-the-api).
- **Authentication:** listed on each endpoint, by the scheme names below.
- **Body format:** `application/json` on every endpoint.
- **Errors:** every endpoint lists `400` and `401`, both using the Error object below. They are not repeated per endpoint.
- **"Generic object":** the source gives only `{"*": string}` for the success response, so the real response fields are not documented.
- **"Not stated":** the source file does not give that detail.

## Calling the API

| Item | Value | Basis |
|---|---|---|
| Staging host | `https://staging.ryse.today` | Supplied docs request |
| API specification | `GET https://staging.ryse.today/api/v1/docs/` | Supplied docs request |
| Base URL for the paths below | `https://staging.ryse.today/api/v1` | **Unconfirmed.** Inferred from the docs URL; no call to a listed endpoint has been seen |
| Production host | not stated | Not supplied |

Headers:

| Header | Value | Basis |
|---|---|---|
| `Authorization` | `Bearer <token>` | Supplied docs request and the `bearerAuth` scheme |
| `Accept` | `application/json` | Supplied docs request |
| `Content-Type` | `application/json` | Request body format in the specification |
| `organisation` | `<organisation id>` | `organisation` scheme in the specification; not sent in the supplied docs request |

The supplied request also carried a cookie and browser headers (`origin`, `referer`, `sec-*`, `user-agent`). Whether the API needs any of them is not known.

Call pattern, using the unconfirmed base URL. This has not been run:

```bash
curl 'https://staging.ryse.today/api/v1/entity/payments/?page=1&page_size=10' \
  -H 'accept: application/json' \
  -H "authorization: Bearer $RYSE_TOKEN" \
  -H "organisation: $ORGANISATION_ID"
```

### Authentication schemes

| Name | Type | Sent as |
|---|---|---|
| bearerAuth | http | `Authorization: Bearer <token>` |
| organisation | apiKey | header `organisation` |
| client | http | header `client` |

The file-level security list and `securityDefinitions` also name an `authorization` header scheme, which is missing from `components.securitySchemes`.

### Error object

| Field | Type |
|---|---|
| status | integer |
| title | string |
| invalid_params | array of object |
| invalid_params[].name | string |

Shared error responses defined: `404NotFound`, `400BadRequest`, `401Unauthorized`, `403Unauthorized`.

## Groups

| Group | Endpoints |
|---|---|
| [Api config](#api-config) | 5 |
| [Entity](#entity) | 1 |
| [Open search apis](#open-search-apis) | 3 |
| [Oauth api](#oauth-api) | 1 |
| [Query](#query) | 413 |
| [Attributes](#attributes) | 8 |
| [Options](#options) | 8 |
| [Orderitempayouts](#orderitempayouts) | 8 |
| [Orderreference](#orderreference) | 8 |
| [Outlets](#outlets) | 8 |
| [Payinchannel](#payinchannel) | 8 |
| [Payments](#payments) | 8 |
| [Payoutchannel](#payoutchannel) | 8 |
| [Payoutconfig](#payoutconfig) | 8 |
| [Payoutsummary](#payoutsummary) | 8 |
| [Products](#products) | 10 |
| [Productwebsiterelationship](#productwebsiterelationship) | 8 |
| [Propertydetails](#propertydetails) | 13 |
| [Redemption](#redemption) | 10 |
| [Voucherpayouts](#voucherpayouts) | 9 |
| [Url generator](#url-generator) | 1 |

## Api config

### `GET /api-configs/list/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This API is used to list all api configs

     Filter can be applied
        -> entity_id, entity_name
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| entity_id | query | integer | not stated |
| entity_name | query | string | not stated |
| is_custom | query | boolean | not stated |
| method | query | string | not stated |
| methods | query | string | not stated |
| is_query_wrapper | query | boolean | not stated |
| page | query | integer | not stated |
| page_size | query | integer | not stated |
| search | query | string | not stated |
| query_id | query | integer | not stated |

**Request body:** no fields listed.

**Response 200:** generic object.

### `POST /api-configs/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
Create API configurations.

URL
`api-config/`

Methods
- POST: Create a new API configuration.
Authentication
Requires authentication.

Request Body
The request must contain a JSON object with the following fields:

- arg_name (string): Name of the API configuration.
- entity (object): Associated entity.
  - entity: Path to the entity model.
  - pk (integer): Primary key of the entity (minimum: 1).
- query (object): Associated query.
  - entity: Path to the query model.
  - pk (integer): Primary key of the query (minimum: 1).
- name (string, maxLength: 128): Name of the configuration.
- description (string): Description of the configuration.
- is_authenticated (boolean): Indicates if authentication is required.
- method (string, maxLength: 128): HTTP method (e.g., GET, POST).
- params (string, maxLength: 128): Query parameters for the API.
- body (string, maxLength: 128): Body of the request.
- url (string, maxLength: 128): URL of the API endpoint.
- is_custom (boolean): Indicates if the configuration is custom.
- response (array of strings): Expected response formats.
- permissions (array of strings): Required permissions.
- headers (array of strings): Additional request headers.

Controller Step:-
    This function follows these steps:
    1. Retrieve the entity ID and query ID from the provided `api_config`.
    2. Check if both the entity ID and query ID are `None`.
        - If both are `None`, raise an `InvalidParameter` exception
          indicating that neither the entity ID nor the query ID was
            found.
    3. Call the `api_config_service.create` method to create the
      APIConfig object.
    4. Save the created APIConfig object to the database using the
      `api_config_db_gateway.create` method.
    5. Return the created APIConfig entity instance.

Response
- 201 CREATED: Returns the created or retrieved API configuration.
```

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| arg_name | not stated | not stated |  |
| entity | not stated | not stated |  |
| query_id | integer | no |  |
| entity_id | integer | no |  |
| name | string | yes |  |
| description | string | no |  |
| is_authenticated | boolean | yes |  |
| method | string | yes |  |
| params | object | no |  |
| body | object | no |  |
| url | string | yes |  |
| is_custom | boolean | yes |  |
| response | array of string | no |  |
| permissions | array of string | no |  |
| headers | array of string | no |  |
| extra_data | object | no |  |

**Response 201:** `pk` (string).

### `PUT /api-configs/{pk}/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
Update an existing API configuration.

URL
`api-config/<int:pk>/`

Methods
- PUT: Update the API configuration identified by the primary key (pk).

Authentication
Requires authentication.

Request Body
The request must contain a JSON object with the following fields:

- arg_name (string): Name of the API configuration.
- entity (object): Associated entity.
  - entity: Path to the entity model.
  - pk (integer): Primary key of the entity (minimum: 1).
- query (object): Associated query.
  - entity: Path to the query model.
  - pk (integer): Primary key of the query (minimum: 1).
- name (string, maxLength: 128, required): Name of the configuration.
- description (string): Description of the configuration.
- is_authenticated (boolean): Indicates if authentication is required.
- method (string, maxLength: 128): HTTP method (e.g., GET, POST).
- params (string, maxLength: 128): Query parameters for the API.
- body (string, maxLength: 128): Body of the request.
- url (string, maxLength: 128): URL of the API endpoint.
- is_custom (boolean): Indicates if the configuration is custom.
- response (array of strings): Expected response formats.
- permissions (array of strings): Required permissions.
- headers (array of strings): Additional request headers.
Controller Steps:
    1. Retrieve the existing APIConfig entity from the database
       using the provided primary key (`pk`).
    2. Call the `api_config_service.update_api_config` method to
        update the existing APIConfig entity with the new data from
         `api_config`.
    3. Save the updated APIConfig entity back to the database using
      the `api_config_db_gateway.update_api_config` method.
    4. Return the updated APIConfig entity.
Response
- 200 OK: Returns the updated API configuration.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| pk | path | not stated | yes |

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| arg_name | not stated | not stated |  |
| entity | not stated | not stated |  |
| query_id | integer | no |  |
| name | string | yes |  |
| description | string | no |  |
| is_authenticated | boolean | no |  |
| method | string | no |  |
| params | object | no |  |
| body | object | no |  |
| url | string | no |  |
| is_custom | boolean | no |  |
| response | array of string | no |  |
| permissions | array of string | no |  |
| headers | array of string | no |  |
| extra_data | object | no |  |

**Response 200:** generic object.

### `GET /api-configs/{pk}/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
Configuration for the 'GET' request method.

Args:
-----
    permissions (dict): A dictionary specifying the permissions required
        to access this endpoint. Empty dictionary means no special
        permissions are required.
    fields (dict): A dictionary of fields to be included in the response.
        Empty dictionary indicates all fields should be included.
    params (dict): A dictionary of query parameters accepted by this
        endpoint. Currently, it accepts no parameters (empty).
    headers (list):None
    serialize_fields (list): A list of fields to be serialized in the
        response. Using ["*"] indicates all fields should be serialized.
    is_authenticated (bool): A boolean indicating whether the request
        requires authentication. True means authentication is required.
    status (int): The HTTP status code returned upon successful request
        processing. In this case, it is 200 (OK).
    description (str): A description of the endpoint's functionality,
        usually providing information about what the API does.
Controller steps:
    ------
    1. Validate the input primary key (`pk`) to ensure it is a valid
       integer.
    2. Call the `retrieve_api_config` method of the
       `api_config_db_gateway` to fetch the API configuration using
       the provided primary key.
    3. Return the retrieved `APIConfig` entity.
Response
- 200 OK: Returns the updated API configuration.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| pk | path | not stated | yes |

**Request body:** no fields listed.

**Response 200:** generic object.

### `DELETE /api-configs/{pk}/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
Configuration for the 'DELETE' request method.

Args:
-----
    permissions (dict): A dictionary specifying the permissions required
        to access this endpoint. An empty dictionary indicates that
        no special permissions are needed.
    fields (dict): A dictionary of fields that may be included in the
        request or response. An empty dictionary means no specific
        fields are defined.
    params (dict): A dictionary of query parameters accepted by this
        endpoint. An empty dictionary indicates that no parameters are
        required.
    headers (list): A list of required headers for the request. In this
        case, no specific headers are required.
    serialize_fields (list): A list of fields to be serialized in the
        response. In this case, only the primary key ('pk') of the
        deleted entity will be serialized.
    is_authenticated (bool): A boolean indicating whether the request
        requires authentication. True means that authentication is
        required for access.
    status (int): The HTTP status code returned upon successful
        processing of the delete request. In this case, it is 200 (OK).
    description (str): A description of the endpoint's functionality,
        usually providing information about what the API does.
Controller Steps:
    ------
    1. Validate the input primary key (`pk`) to ensure it is a valid
       integer.
    2. Call the `delete_api_config` method of the
       `api_config_db_gateway` to delete the API configuration using
       the provided primary key.
    3. Return the deleted `APIConfig` entity.
Response
- 200 OK: Returns the updated API configuration.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| pk | path | not stated | yes |

**Request body:** no fields listed.

**Response 200:** `pk` (string).

## Entity

### `GET /entities/list/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This API is used to list all entities

     Filter can be applied
        -> entity_id, entity_name
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| entity_id | query | integer | not stated |
| entity_name | query | string | not stated |

**Request body:** no fields listed.

**Response 200:** generic object.

## Open search apis

### `POST /operations/{index_name}/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
API to perform a specific operation on the given index
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| index_name | path | not stated | yes |

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| operation | string | yes |  |
| body | object | no |  |
| _pk | integer | no |  |
| entities | array | no |  |
| refresh | boolean | no |  |

**Response 200:** generic object.

### `POST /search/{index_name}/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
API to perform search on the given index
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| index_name | path | not stated | yes |
| page | query | integer | not stated |
| page_size | query | integer | not stated |
| ordering | query | string | not stated |
| order_by | query | string | not stated |

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| filters | object | no |  |
| terms | object | no |  |
| search | object | no |  |
| keys | array | no |  |
| geo_search_data | object | no |  |
| sorting_script | object | no |  |
| pre_sort_script | boolean | no |  |

**Response 200:** generic object.

### `POST /aggregate/{index_name}/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
API to perform aggregation on the given index
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| index_name | path | not stated | yes |
| operation | query | string | not stated |
| aggregation_name | query | string | not stated |
| aggregate_field | query | string | not stated |
| aggregate_only | query | string | not stated |

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| query | object | no |  |
| meta | object | no |  |

**Response 200:** generic object.

## Oauth api

### `POST /oauth-api/`

**Auth:** none

**Description**

```text
Creates a new OAuth API.

Method: POST
Permission: None
Headers: None

Params: None

Fields:
    -> gstack_token (string): Token associated with the OAuth API. Required.
    Maximum length: 512 characters.
    -> gstack_url (string): URL for the OAuth API. Required. Maximum length:
    512 characters.

Serialized Fields: None
Controller Steps:
    1. Use the provided auth token and URL to retrieve the third-party
      user profile information via the accounts API gateway.
    2. If the third-party user profile information is not retrieved,
    raise an InvalidParameter exception indicating that the user
        does not exist.
    3. If the retrieved third-party user profile information does not
    contain an email, raise an InvalidParameter exception indicating that
    there is no email associated with the user.
    4. Use the retrieved email to get the corresponding user ID
        in the gstack system.
    5. Generate an access token using the user ID and gstack client ID.
    6. Return the token JSON representation.

Parameters:
    gstack_token (str): Authentication token.
    gstack_url (str): URL.

Returns:
    str: JSON representation of the generated user token.

Raises:
    InvalidParameter: If the user does not exist or if there
        is no email associated with the user.
Authentication Required: No
Status: 201
```

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| gstack_token | string | yes |  |
| gstack_url | string | yes |  |

**Response 201:** empty object.

## Query

### `POST /get-property-settings-id-optimise/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /admin-pickups-list/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /postcode-validation/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /recent-purchase-history/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /congigurable-validation/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /organisationsetting/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /product-data-manipulation/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-customer-details/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /fetch-voucher-parent-id/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /dummy_os/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-setting-key-id/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /today-so-far/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /formate-magento-data/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /manipulate-magento-options/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-property-details/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /admin-cancellation-list/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /create-category/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-vouchers-by-voucher-id/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get_logo_favicon/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `GET /all_status_get_api/`

**Auth:** `bearerAuth` or `organisation`

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| status | query | string | not stated |

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-outlet-by-category-id/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /products-count/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /create-product-category/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /fetch-attribute/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /check-product-type/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /fetch-pickup/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get_order_data/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /patch-updated-statuses/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /country_names/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-item-id-via-vouchercode/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /fetch-outlets/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /admin-dashboard-order-list/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /fetch-policies/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /admin_fetch_top_active_hotel_users/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /coupon-data-to-get/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /options-count/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /voucher-360-view/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /gte-outlet-ids/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-customer-address/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /orderreference-data-validate/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /month-to-date/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /voucherpayouts-count/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /add-script/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /daily-payout-get-hotels/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /outlet-voucher-redeemed/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /magento-coupan-data/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /check-one-on-one-attribute/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-attribute/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-attribute-opions/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-org-from-web-id/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /product-data-manipulate/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `GET /brand-name-get/`

**Auth:** `bearerAuth` or `organisation`

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| brand | query | string | not stated |
| chain | query | string | not stated |

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /create-form-default/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-itemlevel-data/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /fetch-things-to-note/`

**Auth:** none

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /fetch-product-id/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /orders-count/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /sales-mix-month-to-date/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /orderitempayouts-per-organisation-count/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /logo-update-url-creation/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /fetch-voucher-product/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
this
```

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /attributes-count/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-domain/`

**Auth:** `bearerAuth` or `organisation`

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| pk | query | integer | not stated |

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /admin_fetch_top_hotels_by_transaction_value/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /org-creation/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `GET /org-listing-based-industrys/`

**Auth:** `bearerAuth` or `organisation`

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| page | query | integer | not stated |
| type | query | string | not stated |
| search | query | string | not stated |
| page_size | query | integer | not stated |
| selected_id | query | integer | not stated |

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /atttribute-option-manipulate/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /hotel-details/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /payout-details/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /admin_pending_settlements/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-property-details-and-extra/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /bank-account-details/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-coupon-code/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /sales-by-week/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /query-to-create-attribute-value/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /orderitempayouts-count/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /send-payout-data/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /shipping-report/`

**Auth:** `bearerAuth` or `organisation`

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| page | query | integer | not stated |
| page_size | query | integer | not stated |

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /admin-dashboard-count/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-code-for-providers/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /fetch-orderreference-pk-for-voucher/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /average-order-value/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /payoutsummary-per-organisation-count/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-outlet-id/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-user-data/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /orders-revenue-count-/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /product-sku-validate/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /validation-manage/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-url/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /find-payment-method/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /top-sellers/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-expiry-details/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /fetch-product-sku/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /voucheritempayout-details/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-propertydetails/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /property-name-check/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-existing-attibutes/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /fetch-order-details/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-magento-data/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /unique-name-generate/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-product-from-sku/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /payout-orders/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /payoutsummary-count/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-font-and-color/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /top-customers/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /approval-status/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /fetch-voucher-product-varient/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-product-data/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /make-payload-sku/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /admin-dash-total-order-count/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get_propertydetails/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-unique_password/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /hotel-listing-get/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /chain-organisation-get/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /organisation-get/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /product-details-query/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /organisation/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /brand-organisation-get/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /voucher-product-card/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /onboarding/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /vouchers-sold/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /vouchers-redemmed/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /revenue-generated/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /setup-progress/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /vouchers-expiring/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /manipulate-data/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /voucher-position/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /update-price-in-salerule/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-orders/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /payout-vouchers/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `GET /org-listing-based-industry/`

**Auth:** `bearerAuth` or `organisation`

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| page | query | not stated | not stated |
| type | query | string | not stated |
| search | query | string | not stated |
| page_size | query | not stated | not stated |
| selected_id | query | number | not stated |

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /check-and-create-sku/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /fetch-organisations/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /org-create-pre-validation/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /magento-website-get/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /orders-payout-admin/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /dummy-testing-query/`

**Auth:** `bearerAuth` or `organisation`

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| status | query | string | not stated |

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /hotel-name-get/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /associated-property/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /chain-associated-property/`

**Auth:** none

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `GET /fetch-price/`

**Auth:** `bearerAuth` or `organisation`

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| price | query | string | not stated |

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /voucher-varient-edit/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-attribute-names/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-attribute-set/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `GET /fetch-brand/`

**Auth:** `bearerAuth` or `organisation`

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| brand | query | string | not stated |
| status | query | string | not stated |

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /check-payout/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /sale-reports/`

**Auth:** `bearerAuth` or `organisation`

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| page | query | integer | not stated |
| page_size | query | integer | not stated |

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /brand-associated-property/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /display-brand-for-chains/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /hotel-associated-property/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /view-hotel/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-product-id/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-property-name/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /unique-voucher-template/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /vouchers-payout-admin/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /manipulate-custom-attribute-data/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /display-hotel-for-brands/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /presubmit-validation-hotel/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /hotel-overview/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /voucher-redeem-query/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /chain-overview/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /brand-overview/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-organisation-website/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-current-id/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /generate-notification-name/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /property-validation-check/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get_current_id/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /getnotificationtemplat/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /query-to-redeem/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /getvoucherdetailsfromvouchercode/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /fetch-product-varients/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `GET /chain-name-get/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
Api for getting chain name
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| search | query | string | not stated |
| status | query | string | not stated |

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /organisation-status-get/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get_organisation/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-order-sku/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-org-store-id/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `GET /get-parent/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `GET /get-parent-desc-by-id/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /fetch-hotel-name-and-domain/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /validate-voucher-details/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /attribute-and-option-validation/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /user-dashboard-count/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-storeid/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /order-confirmation/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-product-delivery-data/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-hotel-details/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /voucher-data/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /product-varient-edit/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /orderrefernce/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-voucher-code/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /sales_performance/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /fetch_needs_attention_items/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /order-query/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /chain-brand-based-redemption/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-product-rule/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /country-code-get/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /payouts-admin/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-root-category-id/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /order-line-item-query/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /physical-fulfilment-dashboard/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-eligible-property-toggle/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-hotel-settings/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /manipulate-magento-data/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /fetch-vouchers-on-email/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /order-details-query/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /customer-listing/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-shipments-data/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /org/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /pending-shipments-count/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /order-payout/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-property-details-extra-data/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /voucher-revenue-count/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-associated-hotels/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /calculate-week-admin/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /hoteldetails/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /patch-status/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-vouchers-data/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /monthly-active-users-count/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /cancellations/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-order-items-payouts/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /item-revenue-count/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-voucher-payouts/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /daily-active-users-count/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /outlets-count/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /patch-payout-summary/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-policy-info/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /shipping-carrier-code/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /total-orders-count/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /property-settings/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /edit-outlets/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /redemptions-count/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /voucher-balance-validate/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /property-currency-dropdown/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /payment-information/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /products-setting/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /fetch-expired-records/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /check-if-ref-id-exists-in-orderreference/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /outlets-data/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /cancellation-check/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /view-shipment/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /total-transaction-value-count/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /invoice-generate/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /store-configs-toggles/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /calculate-week/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-product-dataa/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /calculate-time-window/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-roles/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-external_payout_id/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /prodct-setting/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /shipping-providers/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-account-id/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-org-address/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /category-update/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /property-names/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /customer-email-update/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-hotels/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /voucher-email-send/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /payout-settings/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /website-product-validate/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /pickup-query-filters/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /check-voucher-balance-more-or-not/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-additemlevel-notes/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-email-data/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-org-address-from-id/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /update_shipment/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-outlets-id/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /shipment-query-filters/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /payinchannel-per-organisation-count/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-all-coupons-of-single-product/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-customer-via-order-id/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-options-org-specific/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /callback-link/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /orders-item-list/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /temp-setting/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /check-and-create-monetary-editproduct/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /payinchannel-count/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /organisation-deactivated-query/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /ryse-fee-auto-deduct-key/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /check-and-create-monetary/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get_category/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /outlet-name-validation/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /payoutconfig-per-organisation-count/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /sales/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /products-sku-validate/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /customer-details-timezone/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /item-id-fetch/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-payment-method-value/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /hotel-address-and-email/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /payoutconfig-count/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /expiry-extention-dates/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get_store_details/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /add-variant-data/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /discounts-and-promotions/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /order-item-details/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /product-labels-query/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /cancellations-query-filters/`

**Auth:** none

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-pk-from-ref-id/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /payoutchannel-per-organisation-count/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-hotels-for-stripe/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /extract-pickup-date-and-time/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /payoutchannel-count/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /expiry-extend-validation/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /savetemplate/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-default-outlet-address/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /admin-cancellations-filter/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /calculate-gateway-fee/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /order-reference-status/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /promotions-validation/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /user-role-dos-and-dont/`

**Auth:** `bearerAuth` or `organisation`

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| roles | query | string | not stated |
| role_id | query | integer | not stated |

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /create-sku/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /product-filters/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /customer-shipment-data/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-refund-payout/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /check-and-create/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /redemption-reports/`

**Auth:** `bearerAuth` or `organisation`

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| page | query | integer | not stated |
| page_size | query | integer | not stated |

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-voucheritempayouts/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-order-items-invoice/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /fetch_top_sellers/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-associated-hotels-with-parent/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-expired-vouchers/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /admin-pickup-filters/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /type-finder-by-sku/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-toggles-manipulate/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-payin-and-payout/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-vouchers-data-by-order-item-id/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /product-data-validate/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /edittemplate/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /fetch-chains/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /voucher-mail-resend/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /patch-status-in-orders/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /all_status/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-voucher-code-from-item-id/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /defaultcategory-name/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /reconciliation-report/`

**Auth:** `bearerAuth` or `organisation`

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| page | query | integer | not stated |
| page_size | query | integer | not stated |

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /main-dashboard-card-query/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /manipulate-data-for-variant/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /voucherpayouts-per-organisation-count/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /query-to-manipulate-data-for-put-in-products/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-parent-website-id/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `GET /fetch-chains-id/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
fetch chains from id
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| page | query | integer | not stated |
| type | query | string | not stated |
| search | query | string | not stated |
| page_size | query | integer | not stated |
| selected_id | query | integer | not stated |

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /complimentary-voucher-report/`

**Auth:** `bearerAuth` or `organisation`

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| page | query | integer | not stated |
| page_size | query | integer | not stated |

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-stripe-status/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-policies/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-data-for-hotel-put/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-orders-by-orderid/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /option-exists-or-not/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /voucher-code-mail/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /fetch-orderredpk-from-ref-id/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-address-for-complimentary/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /orderreference-count/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-orderitem-details-from-item-id/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /property-setting-details/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /user-screen-data/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /expiry-breakage-report/`

**Auth:** `bearerAuth` or `organisation`

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| page | query | integer | not stated |
| page_size | query | integer | not stated |

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-property-setting-ids/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /top-customers-query-filters/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /orderreference-per-organisation-count/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /fetch_user-records/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /variant-data-create/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-fonts/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /edit-customer/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-time-zones/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-recipient-name-and-email/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /propertydetails-count/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /attribute-handling/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /edit-customers/`

**Auth:** none

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /testing/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /customer-query-filters/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /pdf-without-mail-data/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /propertydetails-per-organisation-count/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get_password/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /customer-report/`

**Auth:** `bearerAuth` or `organisation`

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| page | query | integer | not stated |
| page_size | query | integer | not stated |

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-data-from-products/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /unq-name/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /organisation-create/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-parent-sku/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /voucher-expired-or-not/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-support-details/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-category-id/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /fetch_orders/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-voucher-data/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /redemption-count/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-invoice-link/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `GET /fetch-roles/`

**Auth:** `bearerAuth` or `organisation`

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| search | query | string | not stated |
| selected_id | query | string | not stated |

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-outlets/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `GET /getnotificationtemplates/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /monetary-or-not/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /payments-per-organisation-count/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /property-info/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /top-products-query-filters/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-username/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /edit-products-validation/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /payments-count/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /customer-redeem-details/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /cancellation-requested-items/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /low-stock-query-filters/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /products-per-organisation-count/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /qurey-for-orderitems/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-outlets-category/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /productwebsiterelationship-count/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /voucher-count/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /pending-orders/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /expired-voucher-report/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /voucher_reports/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /stripe-qurey-for-orderitems/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /stripe-array-of-coupons/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /migration-testing/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-organisation-website-cancelled/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /coupon-validation/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /handle-event-pk/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-notes/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /get-domain-from-sku/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

## Attributes

### `DELETE /entity/attributes/{pk}/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of attributes delete API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| pk | path | not stated | yes |
| organisation | header | integer | not stated |

**Request body:** no fields listed.

**Response 200:** `pk` (string).

### `PUT /entity/attributes/{pk}/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of attributes put API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| pk | path | not stated | yes |
| organisation | header | integer | not stated |

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| ref | string or null | no |  |
| name | string or null | no |  |
| is_active | boolean | no |  |
| extra_data | object | no |  |
| property_id | integer or null | no |  |
| created_by_id | integer or null | no |  |
| default_value | string or null | no |  |
| modified_by_id | integer or null | no |  |
| organisation_id | integer | yes |  |

**Response 200:** generic object.

### `PATCH /entity/attributes/{pk}/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of attributes patch API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| pk | path | not stated | yes |
| organisation | header | integer | not stated |

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| ref | string or null | no |  |
| name | string or null | no |  |
| is_active | boolean | no |  |
| extra_data | object | no |  |
| property_id | integer or null | no |  |
| created_by_id | integer or null | no |  |
| default_value | string or null | no |  |
| modified_by_id | integer or null | no |  |
| organisation_id | integer | yes |  |

**Response 200:** generic object.

### `GET /entity/attributes/{pk}/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of attributes retrieve API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| pk | path | not stated | yes |
| organisation | header | integer | not stated |

**Request body:** no fields listed.

**Response 200:** generic object.

### `POST /entity/attributes/bulk-create/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of attributes bulkpost API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| organisation | header | integer | not stated |

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| payload | array of object | no |  |

**Response 200:** generic object.

### `PATCH /entity/attributes/bulk-patch/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of attributes bulk API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| organisation | header | integer | not stated |

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| payload | array of object | no |  |

**Response 200:** generic object.

### `GET /entity/attributes/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of attributes get API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| page | query | integer | not stated |
| search | query | string | not stated |
| ordering | query | string | not stated |
| is_active | query | boolean | not stated |
| page_size | query | integer | not stated |
| property_id | query | integer | not stated |
| selected_id | query | string | not stated |
| property_ids | query | string | not stated |
| created_at__gte | query | string | not stated |
| created_at__lte | query | string | not stated |
| modified_at__gte | query | string | not stated |
| modified_at__lte | query | string | not stated |
| organisation | header | integer | not stated |

**Request body:** no fields listed.

**Response 200:** generic object.

### `POST /entity/attributes/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of attributes post API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| organisation | header | integer | not stated |

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| ref | string or null | no |  |
| name | string or null | no |  |
| is_active | boolean | no |  |
| extra_data | object | no |  |
| property_id | integer or null | no |  |
| created_by_id | integer or null | no |  |
| default_value | string or null | no |  |
| modified_by_id | integer or null | no |  |
| organisation_id | integer | yes |  |

**Response 200:** `pk` (string).

## Options

### `POST /entity/options/bulk-create/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of options bulkpost API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| organisation | header | integer | not stated |

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| payload | array of object | no |  |

**Response 200:** generic object.

### `GET /entity/options/{pk}/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of options retrieve API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| pk | path | not stated | yes |
| organisation | header | integer | not stated |

**Request body:** no fields listed.

**Response 200:** generic object.

### `DELETE /entity/options/{pk}/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of options delete API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| pk | path | not stated | yes |
| organisation | header | integer | not stated |

**Request body:** no fields listed.

**Response 200:** `pk` (string).

### `PUT /entity/options/{pk}/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of options put API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| pk | path | not stated | yes |
| organisation | header | integer | not stated |

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| ref | string or null | no |  |
| label | string or null | no |  |
| is_active | boolean | no |  |
| extra_data | object | no |  |
| is_default | boolean or null | no |  |
| attribute_id | integer or null | no |  |
| created_by_id | integer or null | no |  |
| modified_by_id | integer or null | no |  |
| organisation_id | integer | yes |  |

**Response 200:** generic object.

### `PATCH /entity/options/{pk}/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of options patch API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| pk | path | not stated | yes |
| organisation | header | integer | not stated |

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| ref | string or null | no |  |
| label | string or null | no |  |
| is_active | boolean | no |  |
| extra_data | object | no |  |
| is_default | boolean or null | no |  |
| attribute_id | integer or null | no |  |
| created_by_id | integer or null | no |  |
| modified_by_id | integer or null | no |  |
| organisation_id | integer | yes |  |

**Response 200:** generic object.

### `PATCH /entity/options/bulk-patch/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of options bulk API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| organisation | header | integer | not stated |

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| payload | array of object | no |  |

**Response 200:** generic object.

### `GET /entity/options/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of options get API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| page | query | integer | not stated |
| search | query | string | not stated |
| ordering | query | string | not stated |
| is_active | query | boolean | not stated |
| page_size | query | integer | not stated |
| selected_id | query | string | not stated |
| attribute_id | query | integer | not stated |
| attribute_ids | query | string | not stated |
| created_at__gte | query | string | not stated |
| created_at__lte | query | string | not stated |
| modified_at__gte | query | string | not stated |
| modified_at__lte | query | string | not stated |
| organisation | header | integer | not stated |

**Request body:** no fields listed.

**Response 200:** generic object.

### `POST /entity/options/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of options post API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| organisation | header | integer | not stated |

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| ref | string or null | no |  |
| label | string or null | no |  |
| is_active | boolean | no |  |
| extra_data | object | no |  |
| is_default | boolean or null | no |  |
| attribute_id | integer or null | no |  |
| created_by_id | integer or null | no |  |
| modified_by_id | integer or null | no |  |
| organisation_id | integer | yes |  |

**Response 200:** `pk` (string).

## Orderitempayouts

### `GET /entity/orderitempayouts/{pk}/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of orderitempayouts retrieve API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| pk | path | not stated | yes |
| organisation | header | integer | not stated |

**Request body:** no fields listed.

**Response 200:** generic object.

### `PUT /entity/orderitempayouts/{pk}/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of orderitempayouts put API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| pk | path | not stated | yes |
| organisation | header | integer | not stated |

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| sku | string or null | no |  |
| category | string or null | no |  |
| item_tax | number or null | no |  |
| ryse_fee | number or null | no |  |
| image_url | string or null | no |  |
| is_active | boolean | no |  |
| item_type | string or null | no |  |
| orders_id | integer or null | no |  |
| extra_data | object | no |  |
| issue_type | string or null | no |  |
| item_gross | number or null | no |  |
| payment_id | string or null | no |  |
| gateway_fee | number or null | no |  |
| order_gross | number or null | no |  |
| product_name | string or null | no |  |
| shipment_tax | number or null | no |  |
| variant_name | string or null | no |  |
| created_by_id | integer or null | no |  |
| item_incl_tax | number or null | no |  |
| order_item_id | string or null | no |  |
| shipment_base | number or null | no |  |
| modified_by_id | integer or null | no |  |
| item_base_price | number or null | no |  |
| organisation_id | integer | yes |  |
| property_payout | number or null | no |  |
| treasury_amount | number or null | no |  |
| received_by_ryse | number or null | no |  |
| transaction_type | string or null | no |  |
| payout_summary_id | integer or null | no |  |
| shipment_incl_tax | number or null | no |  |
| item_service_charge | number or null | no |  |
| prorated_item_amount | number or null | no |  |
| item_service_charge_tax | number or null | no |  |
| prorated_shipment_amount | number or null | no |  |
| prorated_item_gateway_fee | number or null | no |  |
| prorated_shipment_gateway_fee | number or null | no |  |

**Response 200:** generic object.

### `DELETE /entity/orderitempayouts/{pk}/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of orderitempayouts delete API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| pk | path | not stated | yes |
| organisation | header | integer | not stated |

**Request body:** no fields listed.

**Response 200:** `pk` (string).

### `PATCH /entity/orderitempayouts/{pk}/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of orderitempayouts patch API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| pk | path | not stated | yes |
| organisation | header | integer | not stated |

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| sku | string or null | no |  |
| category | string or null | no |  |
| item_tax | number or null | no |  |
| ryse_fee | number or null | no |  |
| image_url | string or null | no |  |
| is_active | boolean | no |  |
| item_type | string or null | no |  |
| orders_id | integer or null | no |  |
| extra_data | object | no |  |
| issue_type | string or null | no |  |
| item_gross | number or null | no |  |
| payment_id | string or null | no |  |
| gateway_fee | number or null | no |  |
| order_gross | number or null | no |  |
| product_name | string or null | no |  |
| shipment_tax | number or null | no |  |
| variant_name | string or null | no |  |
| created_by_id | integer or null | no |  |
| item_incl_tax | number or null | no |  |
| order_item_id | string or null | no |  |
| shipment_base | number or null | no |  |
| modified_by_id | integer or null | no |  |
| item_base_price | number or null | no |  |
| organisation_id | integer | yes |  |
| property_payout | number or null | no |  |
| treasury_amount | number or null | no |  |
| received_by_ryse | number or null | no |  |
| transaction_type | string or null | no |  |
| payout_summary_id | integer or null | no |  |
| shipment_incl_tax | number or null | no |  |
| item_service_charge | number or null | no |  |
| prorated_item_amount | number or null | no |  |
| item_service_charge_tax | number or null | no |  |
| prorated_shipment_amount | number or null | no |  |
| prorated_item_gateway_fee | number or null | no |  |
| prorated_shipment_gateway_fee | number or null | no |  |

**Response 200:** generic object.

### `POST /entity/orderitempayouts/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of orderitempayouts post API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| organisation | header | integer | not stated |

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| sku | string or null | no |  |
| category | string or null | no |  |
| item_tax | number or null | no |  |
| ryse_fee | number or null | no |  |
| image_url | string or null | no |  |
| is_active | boolean | no |  |
| item_type | string or null | no |  |
| orders_id | integer or null | no |  |
| extra_data | object | no |  |
| issue_type | string or null | no |  |
| item_gross | number or null | no |  |
| payment_id | string or null | no |  |
| gateway_fee | number or null | no |  |
| order_gross | number or null | no |  |
| product_name | string or null | no |  |
| shipment_tax | number or null | no |  |
| variant_name | string or null | no |  |
| created_by_id | integer or null | no |  |
| item_incl_tax | number or null | no |  |
| order_item_id | string or null | no |  |
| shipment_base | number or null | no |  |
| modified_by_id | integer or null | no |  |
| item_base_price | number or null | no |  |
| organisation_id | integer | yes |  |
| property_payout | number or null | no |  |
| treasury_amount | number or null | no |  |
| received_by_ryse | number or null | no |  |
| transaction_type | string or null | no |  |
| payout_summary_id | integer or null | no |  |
| shipment_incl_tax | number or null | no |  |
| item_service_charge | number or null | no |  |
| prorated_item_amount | number or null | no |  |
| item_service_charge_tax | number or null | no |  |
| prorated_shipment_amount | number or null | no |  |
| prorated_item_gateway_fee | number or null | no |  |
| prorated_shipment_gateway_fee | number or null | no |  |

**Response 200:** `pk` (string).

### `GET /entity/orderitempayouts/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of orderitempayouts get API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| page | query | integer | not stated |
| search | query | string | not stated |
| ordering | query | string | not stated |
| is_active | query | boolean | not stated |
| orders_id | query | integer | not stated |
| page_size | query | integer | not stated |
| orders_ids | query | string | not stated |
| selected_id | query | string | not stated |
| created_at__gte | query | string | not stated |
| created_at__lte | query | string | not stated |
| modified_at__gte | query | string | not stated |
| modified_at__lte | query | string | not stated |
| payout_summary_id | query | integer | not stated |
| payout_summary_ids | query | string | not stated |
| organisation | header | integer | not stated |

**Request body:** no fields listed.

**Response 200:** generic object.

### `POST /entity/orderitempayouts/bulk-create/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of orderitempayouts bulkpost API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| organisation | header | integer | not stated |

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| payload | array of object | no |  |

**Response 200:** generic object.

### `PATCH /entity/orderitempayouts/bulk-patch/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of orderitempayouts bulk API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| organisation | header | integer | not stated |

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| payload | array of object | no |  |

**Response 200:** generic object.

## Orderreference

### `PATCH /entity/orderreference/{pk}/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of orderreference patch API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| pk | path | not stated | yes |
| organisation | header | integer | not stated |

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| tax | number or null | no |  |
| invoice | string or null | no |  |
| buyer_id | integer or null | no |  |
| currency | string or null | no |  |
| discount | number or null | no |  |
| item_tax | number or null | no |  |
| ryse_fee | number or null | no |  |
| store_id | integer or null | no |  |
| is_active | boolean | no |  |
| status_id | integer or null | no |  |
| total_tax | number or null | no |  |
| extra_data | object | no |  |
| issue_type | string or null | no |  |
| item_total | number or null | no |  |
| order_date | string or null | no |  |
| order_type | string or null | no |  |
| website_id | integer or null | no |  |
| order_gross | number or null | no |  |
| order_amount | number or null | no |  |
| payment_date | string or null | no |  |
| reference_id | string or null | no |  |
| shipment_tax | number or null | no |  |
| created_by_id | integer or null | no |  |
| customer_name | string or null | no |  |
| shipment_fees | number or null | no |  |
| customer_email | string or null | no |  |
| modified_by_id | integer or null | no |  |
| payment_method | string or null | no |  |
| service_charge | number or null | no |  |
| voucher_issued | string or null | no |  |
| organisation_id | integer | yes |  |
| received_by_ryse | number or null | no |  |
| transaction_type | string or null | no |  |

**Response 200:** generic object.

### `PUT /entity/orderreference/{pk}/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of orderreference put API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| pk | path | not stated | yes |
| organisation | header | integer | not stated |

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| tax | number or null | no |  |
| invoice | string or null | no |  |
| buyer_id | integer or null | no |  |
| currency | string or null | no |  |
| discount | number or null | no |  |
| item_tax | number or null | no |  |
| ryse_fee | number or null | no |  |
| store_id | integer or null | no |  |
| is_active | boolean | no |  |
| status_id | integer or null | no |  |
| total_tax | number or null | no |  |
| extra_data | object | no |  |
| issue_type | string or null | no |  |
| item_total | number or null | no |  |
| order_date | string or null | no |  |
| order_type | string or null | no |  |
| website_id | integer or null | no |  |
| order_gross | number or null | no |  |
| order_amount | number or null | no |  |
| payment_date | string or null | no |  |
| reference_id | string or null | no |  |
| shipment_tax | number or null | no |  |
| created_by_id | integer or null | no |  |
| customer_name | string or null | no |  |
| shipment_fees | number or null | no |  |
| customer_email | string or null | no |  |
| modified_by_id | integer or null | no |  |
| payment_method | string or null | no |  |
| service_charge | number or null | no |  |
| voucher_issued | string or null | no |  |
| organisation_id | integer | yes |  |
| received_by_ryse | number or null | no |  |
| transaction_type | string or null | no |  |

**Response 200:** generic object.

### `GET /entity/orderreference/{pk}/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of orderreference retrieve API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| pk | path | not stated | yes |
| organisation | header | integer | not stated |

**Request body:** no fields listed.

**Response 200:** generic object.

### `DELETE /entity/orderreference/{pk}/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of orderreference delete API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| pk | path | not stated | yes |
| organisation | header | integer | not stated |

**Request body:** no fields listed.

**Response 200:** `pk` (string).

### `GET /entity/orderreference/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of orderreference get API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| page | query | integer | not stated |
| search | query | string | not stated |
| ordering | query | string | not stated |
| is_active | query | boolean | not stated |
| page_size | query | integer | not stated |
| parent_id | query | integer | not stated |
| status_id | query | integer | not stated |
| parent_ids | query | string | not stated |
| status_ids | query | string | not stated |
| selected_id | query | string | not stated |
| created_at__gte | query | string | not stated |
| created_at__lte | query | string | not stated |
| modified_at__gte | query | string | not stated |
| modified_at__lte | query | string | not stated |
| organisation | header | integer | not stated |

**Request body:** no fields listed.

**Response 200:** generic object.

### `POST /entity/orderreference/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of orderreference post API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| organisation | header | integer | not stated |

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| tax | number or null | no |  |
| invoice | string or null | no |  |
| buyer_id | integer or null | no |  |
| currency | string or null | no |  |
| discount | number or null | no |  |
| item_tax | number or null | no |  |
| ryse_fee | number or null | no |  |
| store_id | integer or null | no |  |
| is_active | boolean | no |  |
| status_id | integer or null | no |  |
| total_tax | number or null | no |  |
| extra_data | object | no |  |
| issue_type | string or null | no |  |
| item_total | number or null | no |  |
| order_date | string or null | no |  |
| order_type | string or null | no |  |
| website_id | integer or null | no |  |
| order_gross | number or null | no |  |
| order_amount | number or null | no |  |
| payment_date | string or null | no |  |
| reference_id | string or null | no |  |
| shipment_tax | number or null | no |  |
| created_by_id | integer or null | no |  |
| customer_name | string or null | no |  |
| shipment_fees | number or null | no |  |
| customer_email | string or null | no |  |
| modified_by_id | integer or null | no |  |
| payment_method | string or null | no |  |
| service_charge | number or null | no |  |
| voucher_issued | string or null | no |  |
| organisation_id | integer | yes |  |
| received_by_ryse | number or null | no |  |
| transaction_type | string or null | no |  |

**Response 200:** `pk` (string).

### `PATCH /entity/orderreference/bulk-patch/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of orderreference bulk API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| organisation | header | integer | not stated |

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| payload | array of object | no |  |

**Response 200:** generic object.

### `POST /entity/orderreference/bulk-create/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of orderreference bulkpost API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| organisation | header | integer | not stated |

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| payload | array of object | no |  |

**Response 200:** generic object.

## Outlets

### `DELETE /entity/outlets/{pk}/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of outlets delete API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| pk | path | not stated | yes |

**Request body:** no fields listed.

**Response 200:** `pk` (string).

### `PUT /entity/outlets/{pk}/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of outlets put API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| pk | path | not stated | yes |

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| code | string or null | no |  |
| name | string or null | no |  |
| is_active | boolean | no |  |
| status_id | integer or null | no |  |
| extra_data | object | no |  |
| website_id | string or null | no |  |
| category_id | integer or null | no |  |
| property_id | integer or null | no |  |
| created_by_id | integer or null | no |  |
| modified_by_id | integer or null | no |  |

**Response 200:** generic object.

### `PATCH /entity/outlets/{pk}/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of outlets patch API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| pk | path | not stated | yes |

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| code | string or null | no |  |
| name | string or null | no |  |
| is_active | boolean | no |  |
| status_id | integer or null | no |  |
| extra_data | object | no |  |
| website_id | string or null | no |  |
| category_id | integer or null | no |  |
| property_id | integer or null | no |  |
| created_by_id | integer or null | no |  |
| modified_by_id | integer or null | no |  |

**Response 200:** generic object.

### `GET /entity/outlets/{pk}/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of outlets retrieve API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| pk | path | not stated | yes |

**Request body:** no fields listed.

**Response 200:** generic object.

### `PATCH /entity/outlets/bulk-patch/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of outlets bulk API.
```

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| payload | array of object | no |  |

**Response 200:** generic object.

### `POST /entity/outlets/bulk-create/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of outlets bulkpost API.
```

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| payload | array of object | no |  |

**Response 200:** generic object.

### `POST /entity/outlets/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of outlets post API.
```

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| code | string or null | no |  |
| name | string or null | no |  |
| is_active | boolean | no |  |
| status_id | integer or null | no |  |
| extra_data | object | no |  |
| website_id | string or null | no |  |
| category_id | integer or null | no |  |
| property_id | integer or null | no |  |
| created_by_id | integer or null | no |  |
| modified_by_id | integer or null | no |  |

**Response 200:** `pk` (string).

### `GET /entity/outlets/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of outlets get API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| page | query | integer | not stated |
| search | query | string | not stated |
| ordering | query | string | not stated |
| is_active | query | boolean | not stated |
| page_size | query | integer | not stated |
| property_id | query | integer | not stated |
| selected_id | query | string | not stated |
| property_ids | query | string | not stated |
| created_at__gte | query | string | not stated |
| created_at__lte | query | string | not stated |
| modified_at__gte | query | string | not stated |
| modified_at__lte | query | string | not stated |

**Request body:** no fields listed.

**Response 200:** generic object.

## Payinchannel

### `GET /entity/payinchannel/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of payinchannel get API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| mode | query | string | not stated |
| page | query | integer | not stated |
| search | query | string | not stated |
| mode_ids | query | string | not stated |
| ordering | query | string | not stated |
| is_active | query | boolean | not stated |
| page_size | query | integer | not stated |
| selected_id | query | string | not stated |
| created_at__gte | query | string | not stated |
| created_at__lte | query | string | not stated |
| modified_at__gte | query | string | not stated |
| modified_at__lte | query | string | not stated |
| external_payin_id | query | string | not stated |
| external_payin_id_ids | query | string | not stated |
| organisation | header | integer | not stated |

**Request body:** no fields listed.

**Response 200:** generic object.

### `POST /entity/payinchannel/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of payinchannel post API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| organisation | header | integer | not stated |

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| mode | string or null | no |  |
| provider | string or null | no |  |
| entity_id | string or null | no |  |
| is_active | boolean | no |  |
| status_id | integer or null | no |  |
| extra_data | object | no |  |
| credentials | string or null | no |  |
| access_token | string or null | no |  |
| created_by_id | integer or null | no |  |
| modified_by_id | integer or null | no |  |
| organisation_id | integer | yes |  |
| external_payin_id | string or null | no |  |

**Response 200:** `pk` (string).

### `GET /entity/payinchannel/{pk}/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of payinchannel retrieve API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| pk | path | not stated | yes |
| organisation | header | integer | not stated |

**Request body:** no fields listed.

**Response 200:** generic object.

### `PUT /entity/payinchannel/{pk}/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of payinchannel put API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| pk | path | not stated | yes |
| organisation | header | integer | not stated |

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| mode | string or null | no |  |
| provider | string or null | no |  |
| entity_id | string or null | no |  |
| is_active | boolean | no |  |
| status_id | integer or null | no |  |
| extra_data | object | no |  |
| credentials | string or null | no |  |
| access_token | string or null | no |  |
| created_by_id | integer or null | no |  |
| modified_by_id | integer or null | no |  |
| organisation_id | integer | yes |  |
| external_payin_id | string or null | no |  |

**Response 200:** generic object.

### `DELETE /entity/payinchannel/{pk}/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of payinchannel delete API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| pk | path | not stated | yes |
| organisation | header | integer | not stated |

**Request body:** no fields listed.

**Response 200:** `pk` (string).

### `PATCH /entity/payinchannel/{pk}/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of payinchannel patch API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| pk | path | not stated | yes |
| organisation | header | integer | not stated |

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| mode | string or null | no |  |
| provider | string or null | no |  |
| entity_id | string or null | no |  |
| is_active | boolean | no |  |
| status_id | integer or null | no |  |
| extra_data | object | no |  |
| credentials | string or null | no |  |
| access_token | string or null | no |  |
| created_by_id | integer or null | no |  |
| modified_by_id | integer or null | no |  |
| organisation_id | integer | yes |  |
| external_payin_id | string or null | no |  |

**Response 200:** generic object.

### `PATCH /entity/payinchannel/bulk-patch/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of payinchannel bulk API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| organisation | header | integer | not stated |

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| payload | array of object | no |  |

**Response 200:** generic object.

### `POST /entity/payinchannel/bulk-create/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of payinchannel bulkpost API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| organisation | header | integer | not stated |

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| payload | array of object | no |  |

**Response 200:** generic object.

## Payments

### `PUT /entity/payments/{pk}/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of payments put API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| pk | path | not stated | yes |
| organisation | header | integer | not stated |

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| amount | integer or null | no |  |
| currency | string or null | no |  |
| response | object or null | no |  |
| store_id | integer or null | no |  |
| is_active | boolean | no |  |
| status_id | integer or null | no |  |
| extra_data | object | no |  |
| website_id | integer or null | no |  |
| employee_id | integer or null | no |  |
| order_ref_id | integer or null | no |  |
| payment_type | string or null | no |  |
| created_by_id | integer or null | no |  |
| modified_by_id | integer or null | no |  |
| payment_status | string or null | no |  |
| organisation_id | integer | yes |  |
| payment_reference_id | string or null | no |  |

**Response 200:** generic object.

### `DELETE /entity/payments/{pk}/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of payments delete API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| pk | path | not stated | yes |
| organisation | header | integer | not stated |

**Request body:** no fields listed.

**Response 200:** `pk` (string).

### `GET /entity/payments/{pk}/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of payments retrieve API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| pk | path | not stated | yes |
| organisation | header | integer | not stated |

**Request body:** no fields listed.

**Response 200:** generic object.

### `PATCH /entity/payments/{pk}/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of payments patch API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| pk | path | not stated | yes |
| organisation | header | integer | not stated |

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| amount | integer or null | no |  |
| currency | string or null | no |  |
| response | object or null | no |  |
| store_id | integer or null | no |  |
| is_active | boolean | no |  |
| status_id | integer or null | no |  |
| extra_data | object | no |  |
| website_id | integer or null | no |  |
| employee_id | integer or null | no |  |
| order_ref_id | integer or null | no |  |
| payment_type | string or null | no |  |
| created_by_id | integer or null | no |  |
| modified_by_id | integer or null | no |  |
| payment_status | string or null | no |  |
| organisation_id | integer | yes |  |
| payment_reference_id | string or null | no |  |

**Response 200:** generic object.

### `POST /entity/payments/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of payments post API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| organisation | header | integer | not stated |

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| amount | integer or null | no |  |
| currency | string or null | no |  |
| response | object or null | no |  |
| store_id | integer or null | no |  |
| is_active | boolean | no |  |
| status_id | integer or null | no |  |
| extra_data | object | no |  |
| website_id | integer or null | no |  |
| employee_id | integer or null | no |  |
| order_ref_id | integer or null | no |  |
| payment_type | string or null | no |  |
| created_by_id | integer or null | no |  |
| modified_by_id | integer or null | no |  |
| payment_status | string or null | no |  |
| organisation_id | integer | yes |  |
| payment_reference_id | string or null | no |  |

**Response 200:** `pk` (string).

### `GET /entity/payments/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of payments get API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| page | query | integer | not stated |
| search | query | string | not stated |
| ordering | query | string | not stated |
| is_active | query | boolean | not stated |
| page_size | query | integer | not stated |
| selected_id | query | string | not stated |
| created_at__gte | query | string | not stated |
| created_at__lte | query | string | not stated |
| modified_at__gte | query | string | not stated |
| modified_at__lte | query | string | not stated |
| organisation | header | integer | not stated |

**Request body:** no fields listed.

**Response 200:** generic object.

### `POST /entity/payments/bulk-create/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of payments bulkpost API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| organisation | header | integer | not stated |

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| payload | array of object | no |  |

**Response 200:** generic object.

### `PATCH /entity/payments/bulk-patch/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of payments bulk API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| organisation | header | integer | not stated |

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| payload | array of object | no |  |

**Response 200:** generic object.

## Payoutchannel

### `PUT /entity/payoutchannel/{pk}/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of payoutchannel put API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| pk | path | not stated | yes |
| organisation | header | integer | not stated |

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| is_active | boolean | no |  |
| extra_data | object | no |  |
| created_by_id | integer or null | no |  |
| payout_period | string or null | no |  |
| modified_by_id | integer or null | no |  |
| organisation_id | integer | yes |  |
| payout_currency | string or null | no |  |
| min_payout_amount | number or null | no |  |
| external_payout_id | string or null | no |  |

**Response 200:** generic object.

### `DELETE /entity/payoutchannel/{pk}/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of payoutchannel delete API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| pk | path | not stated | yes |
| organisation | header | integer | not stated |

**Request body:** no fields listed.

**Response 200:** `pk` (string).

### `GET /entity/payoutchannel/{pk}/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of payoutchannel retrieve API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| pk | path | not stated | yes |
| organisation | header | integer | not stated |

**Request body:** no fields listed.

**Response 200:** generic object.

### `PATCH /entity/payoutchannel/{pk}/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of payoutchannel patch API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| pk | path | not stated | yes |
| organisation | header | integer | not stated |

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| is_active | boolean | no |  |
| extra_data | object | no |  |
| created_by_id | integer or null | no |  |
| payout_period | string or null | no |  |
| modified_by_id | integer or null | no |  |
| organisation_id | integer | yes |  |
| payout_currency | string or null | no |  |
| min_payout_amount | number or null | no |  |
| external_payout_id | string or null | no |  |

**Response 200:** generic object.

### `POST /entity/payoutchannel/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of payoutchannel post API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| organisation | header | integer | not stated |

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| is_active | boolean | no |  |
| extra_data | object | no |  |
| created_by_id | integer or null | no |  |
| payout_period | string or null | no |  |
| modified_by_id | integer or null | no |  |
| organisation_id | integer | yes |  |
| payout_currency | string or null | no |  |
| min_payout_amount | number or null | no |  |
| external_payout_id | string or null | no |  |

**Response 200:** `pk` (string).

### `GET /entity/payoutchannel/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of payoutchannel get API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| page | query | integer | not stated |
| search | query | string | not stated |
| ordering | query | string | not stated |
| is_active | query | boolean | not stated |
| page_size | query | integer | not stated |
| selected_id | query | string | not stated |
| payout_period | query | string | not stated |
| created_at__gte | query | string | not stated |
| created_at__lte | query | string | not stated |
| modified_at__gte | query | string | not stated |
| modified_at__lte | query | string | not stated |
| payout_period_ids | query | string | not stated |
| organisation | header | integer | not stated |

**Request body:** no fields listed.

**Response 200:** generic object.

### `POST /entity/payoutchannel/bulk-create/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of payoutchannel bulkpost API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| organisation | header | integer | not stated |

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| payload | array of object | no |  |

**Response 200:** generic object.

### `PATCH /entity/payoutchannel/bulk-patch/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of payoutchannel bulk API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| organisation | header | integer | not stated |

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| payload | array of object | no |  |

**Response 200:** generic object.

## Payoutconfig

### `PATCH /entity/payoutconfig/bulk-patch/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of payoutconfig bulk API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| organisation | header | integer | not stated |

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| payload | array of object | no |  |

**Response 200:** generic object.

### `GET /entity/payoutconfig/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of payoutconfig get API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| page | query | integer | not stated |
| search | query | string | not stated |
| ordering | query | string | not stated |
| is_active | query | boolean | not stated |
| page_size | query | integer | not stated |
| legal_name | query | string | not stated |
| selected_id | query | string | not stated |
| payout_period | query | string | not stated |
| legal_name_ids | query | string | not stated |
| created_at__gte | query | string | not stated |
| created_at__lte | query | string | not stated |
| modified_at__gte | query | string | not stated |
| modified_at__lte | query | string | not stated |
| payout_period_ids | query | string | not stated |
| organisation | header | integer | not stated |

**Request body:** no fields listed.

**Response 200:** generic object.

### `POST /entity/payoutconfig/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of payoutconfig post API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| organisation | header | integer | not stated |

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| hotel_url | string or null | no |  |
| is_active | boolean | no |  |
| status_id | integer or null | no |  |
| extra_data | object | no |  |
| legal_name | string or null | no |  |
| bank_document | string or null | no |  |
| created_by_id | integer or null | no |  |
| hotel_address | object or null | no |  |
| payout_period | string or null | no |  |
| modified_by_id | integer or null | no |  |
| data_consent_at | string or null | no |  |
| organisation_id | integer | yes |  |
| payout_currency | string or null | no |  |
| onboarding_error | string or null | no |  |
| supplier_country | string or null | no |  |
| min_payout_amount | number or null | no |  |
| supplier_category | string or null | no |  |
| data_consent_by_id | integer or null | no |  |
| data_consent_given | boolean or null | no |  |
| finance_contact_name | string or null | no |  |
| finance_contact_email | string or null | no |  |
| finance_contact_phone | string or null | no |  |
| company_registration_no | string or null | no |  |

**Response 200:** `pk` (string).

### `GET /entity/payoutconfig/{pk}/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of payoutconfig retrieve API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| pk | path | not stated | yes |
| organisation | header | integer | not stated |

**Request body:** no fields listed.

**Response 200:** generic object.

### `PATCH /entity/payoutconfig/{pk}/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of payoutconfig patch API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| pk | path | not stated | yes |
| organisation | header | integer | not stated |

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| hotel_url | string or null | no |  |
| is_active | boolean | no |  |
| status_id | integer or null | no |  |
| extra_data | object | no |  |
| legal_name | string or null | no |  |
| bank_document | string or null | no |  |
| created_by_id | integer or null | no |  |
| hotel_address | object or null | no |  |
| payout_period | string or null | no |  |
| modified_by_id | integer or null | no |  |
| data_consent_at | string or null | no |  |
| organisation_id | integer | yes |  |
| payout_currency | string or null | no |  |
| onboarding_error | string or null | no |  |
| supplier_country | string or null | no |  |
| min_payout_amount | number or null | no |  |
| supplier_category | string or null | no |  |
| data_consent_by_id | integer or null | no |  |
| data_consent_given | boolean or null | no |  |
| finance_contact_name | string or null | no |  |
| finance_contact_email | string or null | no |  |
| finance_contact_phone | string or null | no |  |
| company_registration_no | string or null | no |  |

**Response 200:** generic object.

### `PUT /entity/payoutconfig/{pk}/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of payoutconfig put API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| pk | path | not stated | yes |
| organisation | header | integer | not stated |

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| hotel_url | string or null | no |  |
| is_active | boolean | no |  |
| status_id | integer or null | no |  |
| extra_data | object | no |  |
| legal_name | string or null | no |  |
| bank_document | string or null | no |  |
| created_by_id | integer or null | no |  |
| hotel_address | object or null | no |  |
| payout_period | string or null | no |  |
| modified_by_id | integer or null | no |  |
| data_consent_at | string or null | no |  |
| organisation_id | integer | yes |  |
| payout_currency | string or null | no |  |
| onboarding_error | string or null | no |  |
| supplier_country | string or null | no |  |
| min_payout_amount | number or null | no |  |
| supplier_category | string or null | no |  |
| data_consent_by_id | integer or null | no |  |
| data_consent_given | boolean or null | no |  |
| finance_contact_name | string or null | no |  |
| finance_contact_email | string or null | no |  |
| finance_contact_phone | string or null | no |  |
| company_registration_no | string or null | no |  |

**Response 200:** generic object.

### `DELETE /entity/payoutconfig/{pk}/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of payoutconfig delete API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| pk | path | not stated | yes |
| organisation | header | integer | not stated |

**Request body:** no fields listed.

**Response 200:** `pk` (string).

### `POST /entity/payoutconfig/bulk-create/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of payoutconfig bulkpost API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| organisation | header | integer | not stated |

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| payload | array of object | no |  |

**Response 200:** generic object.

## Payoutsummary

### `PATCH /entity/payoutsummary/bulk-patch/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of payoutsummary bulk API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| organisation | header | integer | not stated |

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| payload | array of object | no |  |

**Response 200:** generic object.

### `GET /entity/payoutsummary/{pk}/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of payoutsummary retrieve API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| pk | path | not stated | yes |
| organisation | header | integer | not stated |

**Request body:** no fields listed.

**Response 200:** generic object.

### `PUT /entity/payoutsummary/{pk}/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of payoutsummary put API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| pk | path | not stated | yes |
| organisation | header | integer | not stated |

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| remarks | string or null | no |  |
| is_active | boolean | no |  |
| status_id | integer or null | no |  |
| extra_data | object | no |  |
| payout_fee | number or null | no |  |
| payout_data | object or null | no |  |
| ryse_payout | number or null | no |  |
| ryse_status | string or null | no |  |
| order_payout | number or null | no |  |
| total_payout | number or null | no |  |
| created_by_id | integer or null | no |  |
| settled_by_id | integer or null | no |  |
| modified_by_id | integer or null | no |  |
| voucher_payout | number or null | no |  |
| organisation_id | integer | yes |  |
| period_end_date | string or null | no |  |
| settlement_date | string or null | no |  |
| period_start_date | string or null | no |  |
| external_payout_id | string or null | no |  |
| ryse_settlement_date | string or null | no |  |
| settlement_reference | string or null | no |  |
| ryse_settlement_reference | string or null | no |  |

**Response 200:** generic object.

### `PATCH /entity/payoutsummary/{pk}/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of payoutsummary patch API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| pk | path | not stated | yes |
| organisation | header | integer | not stated |

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| remarks | string or null | no |  |
| is_active | boolean | no |  |
| status_id | integer or null | no |  |
| extra_data | object | no |  |
| payout_fee | number or null | no |  |
| payout_data | object or null | no |  |
| ryse_payout | number or null | no |  |
| ryse_status | string or null | no |  |
| order_payout | number or null | no |  |
| total_payout | number or null | no |  |
| created_by_id | integer or null | no |  |
| settled_by_id | integer or null | no |  |
| modified_by_id | integer or null | no |  |
| voucher_payout | number or null | no |  |
| organisation_id | integer | yes |  |
| period_end_date | string or null | no |  |
| settlement_date | string or null | no |  |
| period_start_date | string or null | no |  |
| external_payout_id | string or null | no |  |
| ryse_settlement_date | string or null | no |  |
| settlement_reference | string or null | no |  |
| ryse_settlement_reference | string or null | no |  |

**Response 200:** generic object.

### `DELETE /entity/payoutsummary/{pk}/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of payoutsummary delete API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| pk | path | not stated | yes |
| organisation | header | integer | not stated |

**Request body:** no fields listed.

**Response 200:** `pk` (string).

### `POST /entity/payoutsummary/bulk-create/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of payoutsummary bulkpost API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| organisation | header | integer | not stated |

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| payload | array of object | no |  |

**Response 200:** generic object.

### `GET /entity/payoutsummary/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of payoutsummary get API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| page | query | integer | not stated |
| search | query | string | not stated |
| ordering | query | string | not stated |
| is_active | query | boolean | not stated |
| page_size | query | integer | not stated |
| selected_id | query | string | not stated |
| created_at__gte | query | string | not stated |
| created_at__lte | query | string | not stated |
| modified_at__gte | query | string | not stated |
| modified_at__lte | query | string | not stated |
| organisation | header | integer | not stated |

**Request body:** no fields listed.

**Response 200:** generic object.

### `POST /entity/payoutsummary/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of payoutsummary post API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| organisation | header | integer | not stated |

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| remarks | string or null | no |  |
| is_active | boolean | no |  |
| status_id | integer or null | no |  |
| extra_data | object | no |  |
| payout_fee | number or null | no |  |
| payout_data | object or null | no |  |
| ryse_payout | number or null | no |  |
| ryse_status | string or null | no |  |
| order_payout | number or null | no |  |
| total_payout | number or null | no |  |
| created_by_id | integer or null | no |  |
| settled_by_id | integer or null | no |  |
| modified_by_id | integer or null | no |  |
| voucher_payout | number or null | no |  |
| organisation_id | integer | yes |  |
| period_end_date | string or null | no |  |
| settlement_date | string or null | no |  |
| period_start_date | string or null | no |  |
| external_payout_id | string or null | no |  |
| ryse_settlement_date | string or null | no |  |
| settlement_reference | string or null | no |  |
| ryse_settlement_reference | string or null | no |  |

**Response 200:** `pk` (string).

## Products

### `GET /org-listing-based-industryss/`

**Auth:** `bearerAuth` or `organisation`

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| page | query | integer | not stated |
| type | query | string | not stated |
| search | query | string | not stated |
| page_size | query | integer | not stated |
| selected_id | query | integer | not stated |

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `GET /manage-brand-datas/`

**Auth:** `bearerAuth` or `organisation`

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| id | query | integer | not stated |
| name | query | string | not stated |
| page | query | integer | not stated |
| type | query | string | not stated |
| search | query | string | not stated |
| page_size | query | integer | not stated |
| chain_name | query | string | not stated |
| selected_id | query | integer | not stated |

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /entity/products/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of products post API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| organisation | header | integer | not stated |

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| type | string or null | no |  |
| category | string or null | no |  |
| is_active | boolean | no |  |
| parent_id | integer or null | no |  |
| extra_data | object | no |  |
| parent_ref | string or null | no |  |
| sale_rule_id | string or null | no |  |
| created_by_id | integer or null | no |  |
| email_template | string or null | no |  |
| modified_by_id | integer or null | no |  |
| product_ref_id | string or null | no |  |
| organisation_id | integer | yes |  |
| voucher_template | string or null | no |  |

**Response 200:** `pk` (string).

### `GET /entity/products/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of products get API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| page | query | integer | not stated |
| search | query | string | not stated |
| ordering | query | string | not stated |
| is_active | query | boolean | not stated |
| page_size | query | integer | not stated |
| parent_id | query | integer | not stated |
| parent_ids | query | string | not stated |
| selected_id | query | string | not stated |
| created_at__gte | query | string | not stated |
| created_at__lte | query | string | not stated |
| modified_at__gte | query | string | not stated |
| modified_at__lte | query | string | not stated |
| organisation | header | integer | not stated |

**Request body:** no fields listed.

**Response 200:** generic object.

### `PUT /entity/products/{pk}/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of products put API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| pk | path | not stated | yes |
| organisation | header | integer | not stated |

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| type | string or null | no |  |
| category | string or null | no |  |
| is_active | boolean | no |  |
| parent_id | integer or null | no |  |
| extra_data | object | no |  |
| parent_ref | string or null | no |  |
| sale_rule_id | string or null | no |  |
| created_by_id | integer or null | no |  |
| email_template | string or null | no |  |
| modified_by_id | integer or null | no |  |
| product_ref_id | string or null | no |  |
| organisation_id | integer | yes |  |
| voucher_template | string or null | no |  |

**Response 200:** generic object.

### `PATCH /entity/products/{pk}/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of products patch API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| pk | path | not stated | yes |
| organisation | header | integer | not stated |

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| type | string or null | no |  |
| category | string or null | no |  |
| is_active | boolean | no |  |
| parent_id | integer or null | no |  |
| extra_data | object | no |  |
| parent_ref | string or null | no |  |
| sale_rule_id | string or null | no |  |
| created_by_id | integer or null | no |  |
| email_template | string or null | no |  |
| modified_by_id | integer or null | no |  |
| product_ref_id | string or null | no |  |
| organisation_id | integer | yes |  |
| voucher_template | string or null | no |  |

**Response 200:** generic object.

### `GET /entity/products/{pk}/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of products retrieve API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| pk | path | not stated | yes |
| organisation | header | integer | not stated |

**Request body:** no fields listed.

**Response 200:** generic object.

### `DELETE /entity/products/{pk}/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of products delete API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| pk | path | not stated | yes |
| organisation | header | integer | not stated |

**Request body:** no fields listed.

**Response 200:** `pk` (string).

### `POST /entity/products/bulk-create/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of products bulkpost API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| organisation | header | integer | not stated |

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| payload | array of object | no |  |

**Response 200:** generic object.

### `PATCH /entity/products/bulk-patch/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of products bulk API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| organisation | header | integer | not stated |

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| payload | array of object | no |  |

**Response 200:** generic object.

## Productwebsiterelationship

### `POST /entity/productwebsiterelationship/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of productwebsiterelationship post API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| organisation | header | integer | not stated |

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| is_active | boolean | no |  |
| status_id | integer or null | no |  |
| extra_data | object | no |  |
| product_id | integer or null | no |  |
| created_by_id | integer or null | no |  |
| approved_by_id | integer or null | no |  |
| modified_by_id | integer or null | no |  |
| organisation_id | integer | yes |  |
| requested_by_id | integer or null | no |  |
| origin_website_id | integer or null | no |  |
| requested_website_id | integer or null | no |  |

**Response 200:** `pk` (string).

### `GET /entity/productwebsiterelationship/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of productwebsiterelationship get API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| page | query | integer | not stated |
| search | query | string | not stated |
| ordering | query | string | not stated |
| is_active | query | boolean | not stated |
| page_size | query | integer | not stated |
| status_id | query | integer | not stated |
| status_ids | query | string | not stated |
| selected_id | query | string | not stated |
| approved_by_id | query | integer | not stated |
| approved_by_ids | query | string | not stated |
| created_at__gte | query | string | not stated |
| created_at__lte | query | string | not stated |
| requested_by_id | query | integer | not stated |
| modified_at__gte | query | string | not stated |
| modified_at__lte | query | string | not stated |
| requested_by_ids | query | string | not stated |
| organisation | header | integer | not stated |

**Request body:** no fields listed.

**Response 200:** generic object.

### `GET /entity/productwebsiterelationship/{pk}/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of productwebsiterelationship retrieve API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| pk | path | not stated | yes |
| organisation | header | integer | not stated |

**Request body:** no fields listed.

**Response 200:** generic object.

### `PATCH /entity/productwebsiterelationship/{pk}/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of productwebsiterelationship patch API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| pk | path | not stated | yes |
| organisation | header | integer | not stated |

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| is_active | boolean | no |  |
| status_id | integer or null | no |  |
| extra_data | object | no |  |
| product_id | integer or null | no |  |
| created_by_id | integer or null | no |  |
| approved_by_id | integer or null | no |  |
| modified_by_id | integer or null | no |  |
| organisation_id | integer | yes |  |
| requested_by_id | integer or null | no |  |
| origin_website_id | integer or null | no |  |
| requested_website_id | integer or null | no |  |

**Response 200:** generic object.

### `DELETE /entity/productwebsiterelationship/{pk}/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of productwebsiterelationship delete API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| pk | path | not stated | yes |
| organisation | header | integer | not stated |

**Request body:** no fields listed.

**Response 200:** `pk` (string).

### `PUT /entity/productwebsiterelationship/{pk}/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of productwebsiterelationship put API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| pk | path | not stated | yes |
| organisation | header | integer | not stated |

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| is_active | boolean | no |  |
| status_id | integer or null | no |  |
| extra_data | object | no |  |
| product_id | integer or null | no |  |
| created_by_id | integer or null | no |  |
| approved_by_id | integer or null | no |  |
| modified_by_id | integer or null | no |  |
| organisation_id | integer | yes |  |
| requested_by_id | integer or null | no |  |
| origin_website_id | integer or null | no |  |
| requested_website_id | integer or null | no |  |

**Response 200:** generic object.

### `POST /entity/productwebsiterelationship/bulk-create/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of productwebsiterelationship bulkpost API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| organisation | header | integer | not stated |

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| payload | array of object | no |  |

**Response 200:** generic object.

### `PATCH /entity/productwebsiterelationship/bulk-patch/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of productwebsiterelationship bulk API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| organisation | header | integer | not stated |

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| payload | array of object | no |  |

**Response 200:** generic object.

## Propertydetails

### `GET /getdummyapiforconnectors/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
DummyAPI For connectors
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| website_id | query | integer | not stated |

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /postdummyapiforconnector/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `GET /manage-brand-data/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
manage
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| id | query | integer | not stated |
| name | query | string | not stated |
| search | query | string | not stated |
| chain_name | query | string | not stated |

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `GET /get-brands-chain/`

**Auth:** `bearerAuth` or `organisation`

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| id | query | integer | not stated |
| name | query | string | not stated |
| chain_name | query | string | not stated |

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /theme-color-edit/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `PATCH /entity/propertydetails/{pk}/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of propertydetails patch API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| pk | path | not stated | yes |
| organisation | header | integer | not stated |

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| type | string | yes |  |
| details | object or null | no |  |
| is_active | boolean | no |  |
| status_id | integer or null | no |  |
| extra_data | object | no |  |
| website_id | integer or null | no |  |
| created_by_id | integer or null | no |  |
| support_email | string or null | no |  |
| modified_by_id | integer or null | no |  |
| organisation_id | integer | yes |  |
| support_phone_number | string or null | no |  |

**Response 200:** generic object.

### `PUT /entity/propertydetails/{pk}/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of propertydetails put API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| pk | path | not stated | yes |
| organisation | header | integer | not stated |

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| type | string | yes |  |
| details | object or null | no |  |
| is_active | boolean | no |  |
| status_id | integer or null | no |  |
| extra_data | object | no |  |
| website_id | integer or null | no |  |
| created_by_id | integer or null | no |  |
| support_email | string or null | no |  |
| modified_by_id | integer or null | no |  |
| organisation_id | integer | yes |  |
| support_phone_number | string or null | no |  |

**Response 200:** generic object.

### `GET /entity/propertydetails/{pk}/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of propertydetails retrieve API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| pk | path | not stated | yes |
| organisation | header | integer | not stated |

**Request body:** no fields listed.

**Response 200:** generic object.

### `DELETE /entity/propertydetails/{pk}/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of propertydetails delete API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| pk | path | not stated | yes |
| organisation | header | integer | not stated |

**Request body:** no fields listed.

**Response 200:** `pk` (string).

### `POST /entity/propertydetails/bulk-create/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of propertydetails bulkpost API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| organisation | header | integer | not stated |

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| payload | array of object | no |  |

**Response 200:** generic object.

### `GET /entity/propertydetails/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of propertydetails get API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| page | query | integer | not stated |
| type | query | string | not stated |
| search | query | string | not stated |
| ordering | query | string | not stated |
| type_ids | query | string | not stated |
| is_active | query | boolean | not stated |
| page_size | query | integer | not stated |
| selected_id | query | string | not stated |
| created_at__gte | query | string | not stated |
| created_at__lte | query | string | not stated |
| modified_at__gte | query | string | not stated |
| modified_at__lte | query | string | not stated |
| organisation | header | integer | not stated |

**Request body:** no fields listed.

**Response 200:** generic object.

### `POST /entity/propertydetails/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of propertydetails post API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| organisation | header | integer | not stated |

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| type | string | yes |  |
| details | object or null | no |  |
| is_active | boolean | no |  |
| status_id | integer or null | no |  |
| extra_data | object | no |  |
| website_id | integer or null | no |  |
| created_by_id | integer or null | no |  |
| support_email | string or null | no |  |
| modified_by_id | integer or null | no |  |
| organisation_id | integer | yes |  |
| support_phone_number | string or null | no |  |

**Response 200:** `pk` (string).

### `PATCH /entity/propertydetails/bulk-patch/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of propertydetails bulk API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| organisation | header | integer | not stated |

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| payload | array of object | no |  |

**Response 200:** generic object.

## Redemption

### `PATCH /entity/redemption/{pk}/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of redemption patch API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| pk | path | not stated | yes |
| organisation | header | integer | not stated |

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| amount | integer or null | no |  |
| currency | integer or null | no |  |
| order_id | integer or null | no |  |
| is_active | boolean | no |  |
| status_id | integer or null | no |  |
| extra_data | object | no |  |
| website_id | integer or null | no |  |
| employee_id | integer or null | no |  |
| voucher_ref | string or null | no |  |
| created_by_id | integer or null | no |  |
| modified_by_id | integer or null | no |  |
| organisation_id | integer | yes |  |

**Response 200:** generic object.

### `DELETE /entity/redemption/{pk}/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of redemption delete API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| pk | path | not stated | yes |
| organisation | header | integer | not stated |

**Request body:** no fields listed.

**Response 200:** `pk` (string).

### `GET /entity/redemption/{pk}/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of redemption retrieve API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| pk | path | not stated | yes |
| organisation | header | integer | not stated |

**Request body:** no fields listed.

**Response 200:** generic object.

### `PUT /entity/redemption/{pk}/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of redemption put API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| pk | path | not stated | yes |
| organisation | header | integer | not stated |

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| amount | integer or null | no |  |
| currency | integer or null | no |  |
| order_id | integer or null | no |  |
| is_active | boolean | no |  |
| status_id | integer or null | no |  |
| extra_data | object | no |  |
| website_id | integer or null | no |  |
| employee_id | integer or null | no |  |
| voucher_ref | string or null | no |  |
| created_by_id | integer or null | no |  |
| modified_by_id | integer or null | no |  |
| organisation_id | integer | yes |  |

**Response 200:** generic object.

### `POST /entity/redemption/bulk-create/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of redemption bulkpost API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| organisation | header | integer | not stated |

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| payload | array of object | no |  |

**Response 200:** generic object.

### `POST /redemption_histroy/`

**Auth:** `bearerAuth` or `organisation`

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `POST /shipment_listing/`

**Auth:** none

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `PATCH /entity/redemption/bulk-patch/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of redemption bulk API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| organisation | header | integer | not stated |

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| payload | array of object | no |  |

**Response 200:** generic object.

### `POST /entity/redemption/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of redemption post API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| organisation | header | integer | not stated |

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| amount | integer or null | no |  |
| currency | integer or null | no |  |
| order_id | integer or null | no |  |
| is_active | boolean | no |  |
| status_id | integer or null | no |  |
| extra_data | object | no |  |
| website_id | integer or null | no |  |
| employee_id | integer or null | no |  |
| voucher_ref | string or null | no |  |
| created_by_id | integer or null | no |  |
| modified_by_id | integer or null | no |  |
| organisation_id | integer | yes |  |

**Response 200:** `pk` (string).

### `GET /entity/redemption/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of redemption get API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| page | query | integer | not stated |
| search | query | string | not stated |
| ordering | query | string | not stated |
| is_active | query | boolean | not stated |
| page_size | query | integer | not stated |
| selected_id | query | string | not stated |
| created_at__gte | query | string | not stated |
| created_at__lte | query | string | not stated |
| modified_at__gte | query | string | not stated |
| modified_at__lte | query | string | not stated |
| organisation | header | integer | not stated |

**Request body:** no fields listed.

**Response 200:** generic object.

## Voucherpayouts

### `POST /entity/voucherpayouts/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of voucherpayouts post API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| organisation | header | integer | not stated |

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| outlet | string or null | no |  |
| payout | number or null | no |  |
| reason | string or null | no |  |
| outcome | string or null | no |  |
| txn_type | string or null | no |  |
| is_active | boolean | no |  |
| orders_id | integer or null | no |  |
| base_value | number or null | no |  |
| extra_data | object | no |  |
| valid_from | string or null | no |  |
| voucher_id | string or null | no |  |
| expiry_date | string or null | no |  |
| payment_mode | string or null | no |  |
| voucher_code | string or null | no |  |
| created_by_id | integer or null | no |  |
| expiry_amount | number or null | no |  |
| order_item_id | string or null | no |  |
| modified_by_id | integer or null | no |  |
| current_balance | number or null | no |  |
| organisation_id | integer | yes |  |
| redeem_order_id | integer or null | no |  |
| redeemed_amount | number or null | no |  |
| redemption_date | string or null | no |  |
| treasury_credit | number or null | no |  |
| authorised_by_id | integer or null | no |  |
| payout_summary_id | integer or null | no |  |
| remaining_balance | number or null | no |  |
| redemption_outlet_id | integer or null | no |  |
| redemptioption_org_id | integer or null | no |  |
| treasury_closing_balance | number or null | no |  |
| treasury_opening_balance | number or null | no |  |

**Response 200:** `pk` (string).

### `GET /entity/voucherpayouts/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of voucherpayouts get API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| page | query | integer | not stated |
| search | query | string | not stated |
| ordering | query | string | not stated |
| is_active | query | boolean | not stated |
| page_size | query | integer | not stated |
| selected_id | query | string | not stated |
| created_at__gte | query | string | not stated |
| created_at__lte | query | string | not stated |
| modified_at__gte | query | string | not stated |
| modified_at__lte | query | string | not stated |
| payout_summary_id | query | integer | not stated |
| payout_summary_ids | query | string | not stated |
| organisation | header | integer | not stated |

**Request body:** no fields listed.

**Response 200:** generic object.

### `GET /entity/voucherpayouts/{pk}/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of voucherpayouts retrieve API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| pk | path | not stated | yes |
| organisation | header | integer | not stated |

**Request body:** no fields listed.

**Response 200:** generic object.

### `DELETE /entity/voucherpayouts/{pk}/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of voucherpayouts delete API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| pk | path | not stated | yes |
| organisation | header | integer | not stated |

**Request body:** no fields listed.

**Response 200:** `pk` (string).

### `PUT /entity/voucherpayouts/{pk}/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of voucherpayouts put API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| pk | path | not stated | yes |
| organisation | header | integer | not stated |

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| outlet | string or null | no |  |
| payout | number or null | no |  |
| reason | string or null | no |  |
| outcome | string or null | no |  |
| txn_type | string or null | no |  |
| is_active | boolean | no |  |
| orders_id | integer or null | no |  |
| base_value | number or null | no |  |
| extra_data | object | no |  |
| valid_from | string or null | no |  |
| voucher_id | string or null | no |  |
| expiry_date | string or null | no |  |
| payment_mode | string or null | no |  |
| voucher_code | string or null | no |  |
| created_by_id | integer or null | no |  |
| expiry_amount | number or null | no |  |
| order_item_id | string or null | no |  |
| modified_by_id | integer or null | no |  |
| current_balance | number or null | no |  |
| organisation_id | integer | yes |  |
| redeem_order_id | integer or null | no |  |
| redeemed_amount | number or null | no |  |
| redemption_date | string or null | no |  |
| treasury_credit | number or null | no |  |
| authorised_by_id | integer or null | no |  |
| payout_summary_id | integer or null | no |  |
| remaining_balance | number or null | no |  |
| redemption_outlet_id | integer or null | no |  |
| redemptioption_org_id | integer or null | no |  |
| treasury_closing_balance | number or null | no |  |
| treasury_opening_balance | number or null | no |  |

**Response 200:** generic object.

### `PATCH /entity/voucherpayouts/{pk}/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of voucherpayouts patch API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| pk | path | not stated | yes |
| organisation | header | integer | not stated |

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| outlet | string or null | no |  |
| payout | number or null | no |  |
| reason | string or null | no |  |
| outcome | string or null | no |  |
| txn_type | string or null | no |  |
| is_active | boolean | no |  |
| orders_id | integer or null | no |  |
| base_value | number or null | no |  |
| extra_data | object | no |  |
| valid_from | string or null | no |  |
| voucher_id | string or null | no |  |
| expiry_date | string or null | no |  |
| payment_mode | string or null | no |  |
| voucher_code | string or null | no |  |
| created_by_id | integer or null | no |  |
| expiry_amount | number or null | no |  |
| order_item_id | string or null | no |  |
| modified_by_id | integer or null | no |  |
| current_balance | number or null | no |  |
| organisation_id | integer | yes |  |
| redeem_order_id | integer or null | no |  |
| redeemed_amount | number or null | no |  |
| redemption_date | string or null | no |  |
| treasury_credit | number or null | no |  |
| authorised_by_id | integer or null | no |  |
| payout_summary_id | integer or null | no |  |
| remaining_balance | number or null | no |  |
| redemption_outlet_id | integer or null | no |  |
| redemptioption_org_id | integer or null | no |  |
| treasury_closing_balance | number or null | no |  |
| treasury_opening_balance | number or null | no |  |

**Response 200:** generic object.

### `POST /entity/voucherpayouts/bulk-create/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of voucherpayouts bulkpost API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| organisation | header | integer | not stated |

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| payload | array of object | no |  |

**Response 200:** generic object.

### `POST /get-employee-role/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
Get employee role
```

**Request body:** `data` (object, optional). Its contents are not documented.

**Response 200:** generic object.

### `PATCH /entity/voucherpayouts/bulk-patch/`

**Auth:** `bearerAuth` or `organisation`

**Description**

```text
This is the description of voucherpayouts bulk API.
```

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| organisation | header | integer | not stated |

**Request body**

| Field | Type | Required | Description |
|---|---|---|---|
| payload | array of object | no |  |

**Response 200:** generic object.

## Url generator

### `GET /docs/`

**Auth:** `bearerAuth` or `organisation`

**Parameters**

| Name | In | Type | Required |
|---|---|---|---|
| method | query | string | not stated |
| schema | query | boolean | not stated |
| endpoint | query | string | not stated |

**Request body:** no fields listed.

**Response 200:** empty object.
