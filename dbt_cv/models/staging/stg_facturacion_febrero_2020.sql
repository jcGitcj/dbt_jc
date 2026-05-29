
            SELECT
                Nombre,
                Servicios,
                Genero,
                "Fecha Nacimiento",
                Localidad,
                "Fecha factura",
                {{ limpiar_importe('"Importe factura"') }} as Importe,
                {{ mes_letras_2('"Fecha factura"') }} as mes_factura,
                Satisfacción,
                IdComercial
            from {{ ref('facturacion_febrero_2020') }}
        