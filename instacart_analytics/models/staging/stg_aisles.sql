select

    aisle_id,
    aisle

from {{ source('main', 'raw_aisles') }}