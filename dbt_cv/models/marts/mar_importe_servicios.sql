
with union_facturas as (
   Select * from {{ ref('stg_facturacion_abril_2020') }}
   union all
   Select * from {{ ref('stg_facturacion_enero_2020') }}
   union all
   Select * from {{ ref('stg_facturacion_febrero_2020') }}
   union all
   Select * from {{ ref('stg_facturacion_junio_2020') }}
   union all
   Select * from {{ ref('stg_facturacion_marzo_2020') }}
   union all
   Select * from {{ ref('stg_facturacion_mayo_2020') }}
)
Select
    c.Comercial,
    f.mes_factura,
    f.Servicios,
    f.Importe
from union_facturas f
left join {{ ref('stg_comerciales') }} c
on f.IdComercial = c.IdComercial
