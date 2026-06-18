select

    order_id,
    product_id,
    add_to_cart_order,
    reordered

from {{ source('main', 'raw_order_products_prior') }}