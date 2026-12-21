<!doctype html>
<html <?php language_attributes(); ?>>
<head><meta charset="<?php bloginfo('charset'); ?>"><meta name="viewport" content="width=device-width, initial-scale=1"><?php wp_head(); ?></head>
<body <?php body_class(); ?>>
<?php wp_body_open(); ?>
<header><h1><a href="<?php echo esc_url(home_url('/')); ?>"><?php bloginfo('name'); ?></a></h1><p><?php bloginfo('description'); ?></p></header>
<main>
<?php if (have_posts()): while (have_posts()): the_post(); ?>
<article><h2><a href="<?php the_permalink(); ?>"><?php the_title(); ?></a></h2><?php the_content(); ?></article>
<?php endwhile; the_posts_navigation(); else: ?>
<p>No hay contenido disponible para esta dirección.</p>
<?php endif; ?>
</main>
<footer><p>Departamento de informática · Laboratorio IAW</p></footer>
<?php wp_footer(); ?>
</body></html>
