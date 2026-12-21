<?php
// Ejecutar con WP-CLI. Datos ficticios preparados para la práctica.
$f = fopen('/lab/datos/avisos.csv', 'r');
if (!$f) { WP_CLI::error('No se puede abrir el CSV.'); }
$cabecera = fgetcsv($f, 0, ',', '"', '');
if ($cabecera !== ['slug','titulo','contenido']) { WP_CLI::error('Cabecera incorrecta.'); }
while (($fila = fgetcsv($f, 0, ',', '"', '')) !== false) {
    if (count($fila) !== 3) { WP_CLI::error('Se esperaban tres columnas.'); }
    [$slug, $titulo, $contenido] = $fila;
    $slug = sanitize_title($slug);
    $previo = get_page_by_path($slug, OBJECT, 'post');
    $datos = ['post_name'=>$slug, 'post_title'=>sanitize_text_field($titulo),
              'post_content'=>wp_kses_post($contenido), 'post_status'=>'publish', 'post_type'=>'post'];
    if ($previo) { $datos['ID'] = $previo->ID; }
    $id = wp_insert_post($datos, true);
    if (is_wp_error($id)) { WP_CLI::error($id->get_error_message()); }
    WP_CLI::log($slug . ': ID ' . $id);
}
fclose($f);
WP_CLI::success('Tres avisos creados o actualizados por slug; no se duplican al repetir.');
