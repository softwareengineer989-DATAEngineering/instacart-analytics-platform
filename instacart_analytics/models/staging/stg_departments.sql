select

    department_id,
    department

from {{ source('main', 'raw_departments') }}