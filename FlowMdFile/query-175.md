# Query 175: qurey for orderitems

`sql
WITH inputs AS (
    SELECT
        $$qty$$ AS qty,
        '$$sku$$' AS sku,
        $$base_price$$::numeric AS base_price,
        $$item_tax$$::numeric AS item_tax,
        $$discount_amount$$::numeric AS discount_amount,

        COALESCE(
            NULLIF(NULLIF('$$service_charge$$', 'None'), '')::numeric,
            0
        ) AS service_charge,

        $$shipping_fee$$::numeric AS shipping_fee,

        COALESCE(
            NULLIF(NULLIF('$$shipment_tax$$', 'None'), '')::numeric,
            0
        ) AS shipment_tax,

        $$order_gross$$::numeric AS order_gross,
        $$payment_by_monetary_voucher$$::numeric AS monetary_voucher,
        $$payment_received_by_hotel$$::numeric AS hotel_payment,

        ($$gate_fee$$::numeric / 100) AS gateway_fee,

        $$orderref_pk$$ AS orderref_pk,
        $$organisation_id$$ AS organisation_id,

        $$item_type$$::boolean AS is_voucher,

        CASE
            WHEN $$item_type$$::boolean THEN 'voucher'
            ELSE 'product'
        END AS item_type,

        $$item_type$$::boolean AS voucher_details,
        $$item_type$$::boolean AS voucher_exists,

        COALESCE(
            NULLIF(NULLIF('$$is_offline$$', 'None'), '')::boolean,
            FALSE
        ) AS is_offline,

        $$item_id$$ AS item_id,
        '$$order_type$$' AS order_type,
        '$$reference_id$$' AS reference_id,
        '$$customer_name$$' AS customer_name,
        '$$customer_email$$' AS customer_email

),

amounts AS (
    SELECT
        i.*,

        -- Complimentary: Base price + service charge
        -- Other orders: Base price - discount + service charge
        CASE
            WHEN LOWER(TRIM(COALESCE(i.order_type, ''))) = 'complimentary'
            THEN
                i.base_price + i.service_charge
            ELSE
                i.base_price - i.discount_amount + i.service_charge
        END AS item_base_price,

        -- Item inclusive tax
        (
            CASE
                WHEN LOWER(TRIM(COALESCE(i.order_type, ''))) = 'complimentary'
                THEN
                    i.base_price + i.service_charge
                ELSE
                    i.base_price - i.discount_amount + i.service_charge
            END
            + i.item_tax
        ) AS item_incl_tax,

        (
            i.shipping_fee + i.shipment_tax
        ) AS shipment_incl_tax,

        -- Item gross
        (
            CASE
                WHEN LOWER(TRIM(COALESCE(i.order_type, ''))) = 'complimentary'
                THEN
                    i.base_price + i.service_charge
                ELSE
                    i.base_price - i.discount_amount + i.service_charge
            END
            + i.item_tax
            + i.shipping_fee
            + i.shipment_tax
        ) AS item_gross,

        -- Card money received
        CASE
            WHEN i.is_offline
                 OR LOWER(TRIM(COALESCE(i.order_type, ''))) = 'complimentary'
            THEN 0
            ELSE (
                i.order_gross
                + i.discount_amount
                - i.monetary_voucher
                - i.hotel_payment
            )
        END AS card_money_received,

        -- Ryse fee based on item base price
        (
            (
                CASE
                    WHEN LOWER(TRIM(COALESCE(i.order_type, ''))) = 'complimentary'
                    THEN
                        i.base_price + i.service_charge
                    ELSE
                        i.base_price - i.discount_amount + i.service_charge
                END
            )
            * COALESCE(
                (
                    SELECT NULLIF(os.value, '')::numeric
                    FROM organisations_organisationsetting os
                    WHERE os.organisation_id = i.organisation_id
                      AND os.setting_key_id = 35
                      AND os.is_active = TRUE
                      AND os.is_deleted = FALSE
                    LIMIT 1
                ),
                4
            ) / 100
        ) AS ryse_fee

    FROM inputs i
),

prorations AS (
    SELECT
        a.*,

        (
            a.card_money_received
            * a.item_gross
            / NULLIF(a.order_gross, 0)
        ) AS payment_into_ryse_gateway,

        (
            a.card_money_received
            * a.item_incl_tax
            / NULLIF(a.order_gross, 0)
        ) AS prorated_item_amount,

        (
            a.card_money_received
            * a.shipment_incl_tax
            / NULLIF(a.order_gross, 0)
        ) AS prorated_shipment_amount

    FROM amounts a
),

fees AS (
    SELECT
        p.*,

        (
            p.gateway_fee
            * p.prorated_item_amount
            / NULLIF(p.card_money_received, 0)
        ) AS prorated_item_gateway_fee,

        (
            p.gateway_fee
            * p.prorated_shipment_amount
            / NULLIF(p.card_money_received, 0)
        ) AS prorated_shipment_gateway_fee

    FROM prorations p
),

voucher_payout_check AS (
    SELECT
        f.orderref_pk,
        EXISTS (
            SELECT 1
            FROM voucherpayouts vp
            WHERE vp.orders_id = f.orderref_pk
              AND LOWER(TRIM(COALESCE(vp.payment_mode, ''))) = 'migrated'
        ) AS is_migrated
    FROM fees f
)

SELECT
    f.qty,
    f.sku,

    ROUND(f.ryse_fee, 2) AS ryse_fee,

    TRUE AS is_active,

    f.item_type AS item_type,

    f.orderref_pk AS orders_id,

    '{}'::json AS extra_data,

    ROUND(f.item_gross, 2) AS item_gross,

    f.order_type,

    ROUND(f.shipping_fee, 2) AS shipment_base,

    ROUND(f.shipment_tax, 2) AS shipment_tax,

    ROUND(f.shipment_incl_tax, 2) AS shipment_incl_tax,

    ROUND(f.order_gross, 2) AS order_gross,

    ROUND(f.card_money_received, 2) AS card_money_received,

    ROUND(f.payment_into_ryse_gateway, 2)
        AS payment_into_ryse_gateway,

    ROUND(f.gateway_fee, 2) AS gateway_fee,

    f.orderref_pk AS orderref_pk,

    f.reference_id,

    f.customer_name,

    f.item_id AS order_item_id,

    ROUND(f.item_base_price, 2) AS item_base_price,

    ROUND(f.service_charge, 2) AS service_charge,

    ROUND(f.item_tax, 2) AS item_tax,

    ROUND(f.item_incl_tax, 2) AS item_incl_tax,

    f.customer_email,

    f.voucher_exists,

    f.organisation_id,

    'order' AS transaction_type,

    ROUND(f.prorated_item_amount, 2)
        AS prorated_item_amount,

    ROUND(f.prorated_shipment_amount, 2)
        AS prorated_shipment_amount,

    ROUND(f.prorated_item_gateway_fee, 2)
        AS prorated_item_gateway_fee,

    ROUND(f.prorated_shipment_gateway_fee, 2)
        AS prorated_shipment_gateway_fee,

    -- Property payout
    CASE
        WHEN vpc.is_migrated THEN
            ROUND(0, 2)

        WHEN f.is_offline THEN
            ROUND(-f.ryse_fee, 2)

        WHEN f.voucher_details AND NOT f.is_offline THEN
            ROUND(0, 2)

        ELSE
            ROUND(
                f.prorated_item_amount
                + f.prorated_shipment_amount
                - f.prorated_item_gateway_fee
                - f.prorated_shipment_gateway_fee
                - f.ryse_fee,
                2
            )
    END AS property_payout,

    -- Treasury amount
    CASE
        WHEN f.is_offline THEN
            ROUND(0, 2)

        WHEN f.voucher_details THEN
            ROUND(
                f.prorated_item_amount
                - f.prorated_item_gateway_fee
                - f.ryse_fee,
                2
            )

        ELSE
            ROUND(0, 2)
    END AS treasury_amount

FROM fees f
LEFT JOIN voucher_payout_check vpc
    ON vpc.orderref_pk = f.orderref_pk;
`
