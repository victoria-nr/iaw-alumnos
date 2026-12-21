<?php
// Mismo esquema que el importador; solo contenido, nunca usuarios ni claves.
$f = fopen('php://stdout', 'w');
fputcsv($f, ['slug','titulo','contenido'], ',', '"', '');
foreach (get_posts(['post_type'=>'post','post_status'=>'publish','numberposts'=>-1,'orderby'=>'ID','order'=>'ASC']) as $post) {
    fputcsv($f, [$post->post_name,$post->post_title,$post->post_content], ',', '"', '');
}
fclose($f);
