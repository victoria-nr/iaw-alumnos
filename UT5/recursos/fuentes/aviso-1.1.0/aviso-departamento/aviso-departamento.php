<?php
/*
Plugin Name: Aviso del departamento
Description: Muestra un aviso de estado mediante un shortcode.
Version: 1.1.0
License: GPL-2.0-or-later
*/
if (!defined('ABSPATH')) { exit; }

function iaw_estado_datos($estado) {
    $estados = [
        'operativo' => 'Servicio operativo',
        'mantenimiento' => 'Servicio en mantenimiento',
    ];
    if (array_key_exists($estado, $estados)) {
        return ['clase' => $estado, 'texto' => $estados[$estado]];
    }
    return ['clase' => 'desconocido', 'texto' => 'Estado no reconocido'];
}

function iaw_estado_shortcode($atributos = []) {
    $atributos = shortcode_atts(['estado' => 'operativo'], $atributos, 'estado_servicio');
    $datos = iaw_estado_datos($atributos['estado']);
    return '<p class="estado-servicio estado-servicio--' . esc_attr($datos['clase']) . '">'
        . esc_html($datos['texto']) . '</p>';
}
add_shortcode('estado_servicio', 'iaw_estado_shortcode');

function iaw_estado_estilos() {
    wp_enqueue_style('iaw-estado', plugins_url('assets/estilo.css', __FILE__), [], '1.1.0');
}
add_action('wp_enqueue_scripts', 'iaw_estado_estilos');
