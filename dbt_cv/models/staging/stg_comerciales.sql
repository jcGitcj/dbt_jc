
    Select
        IdComercial,
        Nombre as Comercial
    from {{ ref('comerciales') }}
