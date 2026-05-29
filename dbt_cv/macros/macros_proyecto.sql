-- Macro para limpiar el importe
{% macro limpiar_importe(columna) %}
    cast(
        replace(
            replace({{ columna }},' €',''),
            ',','.'
        ) as decimal(10, 2)
    )
{% endmacro %}
-- Macro para obtener el mes, para fecha en formato estandard
{% macro mes_letras(columna) %}
    case
        when month(strptime({{ columna}}, '%d/%m/%Y')) = 1 then 'Enero'
        when month(strptime({{ columna}}, '%d/%m/%Y')) = 2 then 'Febrero'
        when month(strptime({{ columna}}, '%d/%m/%Y')) = 3 then 'Marzo'
        when month(strptime({{ columna}}, '%d/%m/%Y')) = 4 then 'Abril'
        when month(strptime({{ columna}}, '%d/%m/%Y')) = 5 then 'Mayo'
        when month(strptime({{ columna}}, '%d/%m/%Y')) = 6 then 'Junio'
        when month(strptime({{ columna}}, '%d/%m/%Y')) = 7 then 'Julio'
        when month(strptime({{ columna}}, '%d/%m/%Y')) = 8 then 'Agosto'
        when month(strptime({{ columna}}, '%d/%m/%Y')) = 9 then 'Septiembre'
        when month(strptime({{ columna}}, '%d/%m/%Y')) = 10 then 'Octubre'
        when month(strptime({{ columna}}, '%d/%m/%Y')) = 11 then 'Noviembre'
        when month(strptime({{ columna}}, '%d/%m/%Y')) = 12 then 'Diciembre'
    end
{% endmacro %}
-- Macro para obtener el mes si viene con el formato MM-YY
{% macro mes_letras_2(columna) %}
    case left({{ columna}}, 3)
        when 'ene' then 'Enero'
        when 'feb' then 'Febrero'
        when 'mar' then 'Marzo'
        when 'abr' then 'Abril'
        when 'may' then 'Mayo'
        when 'jun' then 'Junio'
        when 'jul' then 'Julio'
        when 'ago' then 'Agosto'
        when 'sep' then 'Septiembre'
        when 'oct' then'Octubre'
        when 'nov' then 'Noviembre'
        when 'dic' then 'Diciembre'
    end
{% endmacro %}