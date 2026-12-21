<?php
// Solo borra permanentemente los tres avisos ficticios identificados por slug.
foreach (['bienvenida','mantenimiento','contacto'] as $slug) {
    $post = get_page_by_path($slug, OBJECT, 'post');
    if ($post) { wp_delete_post($post->ID, true); }
}
WP_CLI::success('Retirados los tres avisos de prueba.');
